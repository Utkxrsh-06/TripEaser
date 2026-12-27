# TripEaser

**Plan smarter. Travel better. Spend together. Pack confidently.**

TripEaser is a local-first travel planning workspace. Trips and module data stay in this browser's IndexedDB by default. AI and weather calls use the optional FastAPI service; AI keys stay on the backend.

## Run locally

Requirements: Node.js 20+ and npm. Python 3.11+ is needed for the optional API.

```sh
npm ci
npm run dev
```

Build with `npm run build`; run lint with `npm run lint` and frontend unit tests with `npm test`.

## Optional API

```sh
cd backend
python -m venv .venv
# Activate the environment, then:
pip install -r requirements-dev.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

Configure `VITE_API_BASE_URL=http://localhost:8000/api/v1` in a root `.env.local` if the browser app runs on a different origin. Configure one AI provider in `backend/.env` with `AI_PROVIDER=openai` and `OPENAI_API_KEY`, or `AI_PROVIDER=gemini` and `GEMINI_API_KEY`. Provider keys must never go into frontend variables. Health check: `GET http://localhost:8000/api/v1/health`.

Weather uses Open-Meteo and does not need a key. Add approximate destination coordinates in trip details; the app asks before sending dates and coordinates. Forecasts are available only within the forecast horizon. AI itinerary, assistant, and experience ideas require a configured provider and ask before sending the selected details. AI suggestions are unverified and are not live search results. The assistant cannot book or edit data.

Docker Compose starts the optional API: `docker compose up --build`.

## Included workflows

- Create, edit, archive, duplicate (including associated plans), select, import, export, and delete trips. Trip deletion cascades across itinerary, expenses, packing, bookings, and settlements.
- Add, edit, remove, and organize day-by-day activities; draft itinerary ideas with AI; order coordinate-tagged stops approximately by straight-line distance; export a PDF. Timed and locked stops stay fixed. This is not road or transit routing.
- Get consent-based weather forecasts when the trip coordinates and dates fit the provider horizon.
- Record expenses with equal, exact amount, percentage, or shares splits; view member balances and suggested settlements; record or undo an externally completed payment. TripEaser does not move money.
- Maintain a packing checklist with starter suggestions, custom items, notes, categories, and PDF export.
- Save and compare clearly labeled sample transport options for flights, trains, and buses. They are not live fares or inventory.
- Use the AI trip assistant and experience idea finder. Experience ideas are prompts only, not verified venues, opening hours, prices, or booking links.

## Data and limitations

IndexedDB data is tied to this browser profile and device. Export trip JSON for backup or transfer. Imports validate data and assign new identifiers. PDFs are reports and do not replace editable data. Clearing browser storage can remove local data.

Live booking inventory, affiliate links, payments, map display, geocoding, verified local listings, and discount provider integrations are not included. No user account or server-side trip persistence is included. Never describe sample booking values or AI suggestions as live facts.

## Architecture

- `src/db.ts`: versioned Dexie schema, local repositories, cascading deletion, and validated trip JSON serialization.
- `src/finance.ts`: cent-accurate splits, member balances, and settlement suggestions.
- `src/routeOptimizer.ts`: approximate straight-line stop ordering.
- `src/App.tsx`: routed app shell and trip-centered modules.
- `backend/app`: FastAPI health, AI, and weather endpoints. The backend does not persist trip data.

## Checks

`npm test` runs frontend unit tests. `npm run test:e2e` runs the Playwright workspace smoke test (install Chromium first with `npx playwright install chromium`). `python -m pytest backend/tests -q` runs API tests.
