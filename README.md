# CastForge *(formerly `ai-webinar-producer`)*

Live webinar studio and run-of-show planner with a non-TS **Python** backend API (`api/`), standalone PostgreSQL 17 + Redis 7 Compose stack, Prometheus monitoring config, and Next.js frontend UI.

> **Repo rename note:** GitHub repository rename from `ai-webinar-producer` → `CastForge` is queued pending `gh` plugin reconnect (or manual rename in GitHub Settings).

## Architecture (Frontend-Only TypeScript)
- **Frontend (`app/`):** Next.js 14 + React + TypeScript + Tailwind CSS.
- **Backend (`api/`):** Python 3.13 run-of-show validation API (`/health`, `/ready`, `/metrics` Prometheus, `/api/schedule/validate`).
- **Database & Cache:** Standalone PostgreSQL 17 + Redis 7 (no Supabase).
- **Observability & Load Testing:** Prometheus (`monitoring/prometheus.yml`) + k6 (`loadtest/k6_smoke.js`).
- **Checks & CI:** Python 3 (`unittest`) and ESLint/Next build.

## Getting Started

```bash
npm install
npm run lint
npm run dev
```

Run Python tests (including CastForge API validation):

```bash
python3 -B -m unittest discover -s tests
```
