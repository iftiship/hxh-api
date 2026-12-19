# Hunter × Hunter API v1.0.0

A clean, fast, relational REST API for the **Hunter × Hunter** universe — complete with a dark interactive documentation & gallery website served directly from FastAPI.

## Run Locally

```powershell
cd hxh-api
python -m venv .venv
.\.venv\Scripts\activate      # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
uvicorn main:app --reload
```

- **Branded Portal (Home, Gallery, Docs, Endpoints):** `http://127.0.0.1:8000/`
- **Interactive Swagger UI:** `http://127.0.0.1:8000/docs`
- **API Base URL:** `http://127.0.0.1:8000/api/v1`
- **Health Check:** `http://127.0.0.1:8000/health`

## Resources

- `/api/v1/characters` — 18 characters with numeric IDs (`1 = Gon`, `2 = Killua`, …), search (`?q=`), filters, plus `/{id}/full-profile`, `/{id}/abilities`, `/{id}/affiliations`, `/{id}/battles`, `/{id}/stats`, and `/random`
- `/api/v1/nen-types` — 6 Nen types with exact hexagon affinity % and water divination tests
- `/api/v1/nen-techniques` — 11 Basic & Advanced techniques
- `/api/v1/nen-abilities` — 24 Hatsu abilities linked to users & Nen types
- `/api/v1/greed-island-cards` — 20 iconic cards with numbers, ranks (`SS–F`), categories & effects
- `/api/v1/affiliations` — 6 major factions (Phantom Troupe, Zoldycks, Hunter Association, Zodiacs, Chimera Ants, Nostrade Family)
- `/api/v1/battles` — 10 iconic battles linked to arcs, locations & participants
- `/api/v1/locations` — 10 major locations
- `/api/v1/arcs` — All 8 canonical story arcs

## Free Hosting (Render)

1. Connect this GitHub repo to [Render](https://render.com) as a **Web Service** (or Blueprint — `render.yaml` is included).
2. Build command: `pip install -r requirements.txt`
3. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Health check path: `/health`
