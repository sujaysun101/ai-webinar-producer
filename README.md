# ai-webinar-producer

Next.js web application (with Anthropic SDK integration) and deterministic Python run-of-show utilities (`tools/`) for planning and validating live webinars.

## Features

- **Webinar studio app (`app/`)**: Next.js 14 App Router interface backed by `@anthropic-ai/sdk` (configure `ANTHROPIC_API_KEY` via `.env.local` — never commit keys).
- **Run-of-show validation (`tools/show.py`, `tools/show_schedule.py`)**: Detects overlapping and out-of-order schedule segments deterministically.
- **Engagement scoring (`tools/engagement_score.py`)**: Lightweight scoring utility tested with Python `unittest`.

## Tech Stack

- **Web**: Next.js 14, React 18, TypeScript, Tailwind CSS.
- **AI SDK**: `@anthropic-ai/sdk`.
- **Checks & CI**: Python 3 (`unittest`) and ESLint/Next build.

## Getting Started

```bash
npm install
npm run lint
npm run dev
```

Run Python utility tests:

```bash
python3 -B -m unittest discover -s tests
```
