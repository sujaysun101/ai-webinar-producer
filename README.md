# Matinee *(formerly `ai-webinar-producer`)*

Calm, practical **B2B webinar pre-production desk** turning a one-page speaker brief into a conflict-free run-of-show timeline and slide blueprint.

> **Brand rename note:** Canonical V2 brand is **`Matinee`** (`ai-webinar-producer` → `Matinee`).

## Architecture (Frontend-Only TypeScript)
- **Frontend (`app/`):** Next.js 14 + React + TypeScript + Tailwind CSS (short producer actions: `Check Timing`, `Resolve Overlap`, `Export Show Sheet`).
- **Backend (`api/`):** Non-TS **Python 3.13** API (`/health`, `/ready`, `/metrics` Prometheus, `/api/schedule/validate`, HTML studio UI, engagement scorer, formula-safe CSV & Markdown run-sheet exports).
- **Database & Cache:** Standalone PostgreSQL 17 + Redis 7 (no Supabase).
- **Observability & Load Testing:** Prometheus (`monitoring/prometheus.yml`) + k6 (`loadtest/k6_smoke.js`).

## Getting Started

```bash
npm install
npm run lint
npm run dev
```

## Verification

```bash
python3 -B -m unittest discover -s tests -v
```
