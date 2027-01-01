"""CastForge (formerly ai-webinar-producer) pure-stdlib HTTP server.

Exposes:
- GET  /health
- GET  /ready
- GET  /metrics              (Prometheus text format)
- GET  /                     (HTML studio UI)
- POST /api/schedule/validate
"""

from __future__ import annotations

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from api.service import is_ready, validate_run_of_show

MAX_BODY_BYTES = 512 * 1024
_lock = threading.Lock()
_validated_total = 0


def _inc_validated() -> int:
    global _validated_total
    with _lock:
        _validated_total += 1
        return _validated_total


def _get_validated() -> int:
    with _lock:
        return _validated_total


def _allowed_origins() -> set[str]:
    raw = os.environ.get("ALLOWED_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000")
    return {item.strip() for item in raw.split(",") if item.strip() and item.strip() != "*"}


def render_studio_html() -> str:
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>CastForge — Webinar Run-of-Show Studio</title>
  <style>
    body { font-family: ui-sans-serif, system-ui, sans-serif; background: #f8f7f4; color: #1a1a1a; margin: 0; }
    header { padding: 1rem 2rem; background: #fff; border-bottom: 1px solid #e5e2dc; display: flex; justify-content: space-between; }
    main { max-width: 820px; margin: 2rem auto; padding: 0 1.25rem; }
    .card { background: #fff; border: 1px solid #e5e2dc; padding: 1.5rem; }
    textarea { width: 100%; min-height: 200px; font-family: ui-monospace, monospace; padding: .7rem; border: 1px solid #d4d0c7; }
    button { margin-top: .75rem; background: #1a1a1a; color: #fff; border: 0; padding: .6rem 1.2rem; cursor: pointer; font-weight: 600; }
    pre { background: #f4f2ec; padding: .85rem; overflow-x: auto; font-size: .85rem; }
  </style>
</head>
<body>
  <header><strong>CastForge</strong><span style="color:#666">Python API &middot; Run-of-Show Validator</span></header>
  <main>
    <section class="card">
      <h1>Validate Webinar Run-of-Show</h1>
      <p>Submit JSON segments to check durations, ordering, and overlapping live cues.</p>
      <textarea id="payload">[
  {"title": "Intro", "start_min": 0, "end_min": 5},
  {"title": "Product Demo", "start_min": 5, "end_min": 25},
  {"title": "Live Q&A", "start_min": 25, "end_min": 40}
]</textarea>
      <button onclick="runCheck()">Validate Schedule</button>
      <pre id="out">Click Validate Schedule to run against /api/schedule/validate.</pre>
    </section>
  </main>
  <script>
    async function runCheck() {
      const out = document.getElementById('out');
      try {
        const segments = JSON.parse(document.getElementById('payload').value);
        const res = await fetch('/api/schedule/validate', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ segments })
        });
        out.textContent = JSON.stringify(await res.json(), null, 2);
      } catch (err) {
        out.textContent = String(err);
      }
    }
  </script>
</body>
</html>"""


def handle_schedule_payload(payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    """Validate incoming POST /api/schedule/validate JSON payload."""
    segments = payload.get("segments")
    if not isinstance(segments, list):
        return 400, {"error": "segments must be a JSON list"}
    try:
        res = validate_run_of_show(segments)
    except ValueError as exc:
        return 422, {"error": str(exc)}
    _inc_validated()
    return 200, {
        "valid": res.valid,
        "segment_count": res.segment_count,
        "total_duration_min": res.total_duration_min,
        "overlaps": res.overlaps,
    }


def render_prometheus_metrics() -> str:
    return (
        "# HELP castforge_schedules_validated_total Total webinar schedules validated\n"
        "# TYPE castforge_schedules_validated_total counter\n"
        f"castforge_schedules_validated_total {_get_validated()}\n"
    )


class CastForgeHandler(BaseHTTPRequestHandler):
    def _send(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        origin = self.headers.get("Origin", "")
        if origin and origin in _allowed_origins():
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, status: int, payload: dict[str, Any]) -> None:
        self._send(status, json.dumps(payload).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/":
            self._send(200, render_studio_html().encode("utf-8"), "text/html; charset=utf-8")
            return
        if self.path == "/health":
            self._send_json(200, {"status": "ok", "service": "castforge-api"})
            return
        if self.path == "/ready":
            ok, reason = is_ready()
            self._send_json(200 if ok else 503, {"status": "ready" if ok else "not_ready", "reason": reason})
            return
        if self.path == "/metrics":
            self._send(200, render_prometheus_metrics().encode("utf-8"), "text/plain; version=0.0.4; charset=utf-8")
            return
        self._send_json(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/api/schedule/validate":
            self._send_json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > MAX_BODY_BYTES:
            self._send_json(413 if length > MAX_BODY_BYTES else 400, {"error": "invalid body size"})
            return
        try:
            payload = json.loads(self.rfile.read(length))
        except json.JSONDecodeError:
            self._send_json(400, {"error": "invalid json"})
            return
        if not isinstance(payload, dict):
            self._send_json(400, {"error": "json body must be an object"})
            return
        code, body = handle_schedule_payload(payload)
        self._send_json(code, body)


def main() -> None:
    port = int(os.environ.get("PORT", "8094"))
    server = ThreadingHTTPServer(("0.0.0.0", port), CastForgeHandler)
    server.serve_forever()


if __name__ == "__main__":
    main()
