![Hunter × Hunter API banner](static/assets/readme-banner.jpg)

# Hunter × Hunter API

![Tests](https://github.com/iftiship/hxh-api/actions/workflows/tests.yml/badge.svg)

A REST API for characters, Nen types, techniques, Hatsu abilities, Greed Island cards, affiliations, battles, locations, arcs, and episodes from Hunter × Hunter. Hosted live at [hxh-api-6khk.onrender.com](https://hxh-api-6khk.onrender.com/) with an interactive explorer and Swagger docs, or run it yourself locally. All the data is JSON files in [`data/`](data), so you can also read those directly without running anything.

## Live Deployment

- **Branded Portal (Home, Gallery, Docs, Endpoints):** https://hxh-api-6khk.onrender.com/
- **Interactive Swagger UI:** https://hxh-api-6khk.onrender.com/docs
- **API Base URL:** https://hxh-api-6khk.onrender.com/api/v1
- **Health Check:** https://hxh-api-6khk.onrender.com/health

## Run Locally

```sh
git clone https://github.com/iftiship/hxh-api.git
cd hxh-api
pip install -r requirements.txt
uvicorn main:app --reload
```

- **Branded Portal (Home, Gallery, Docs, Endpoints):** `http://127.0.0.1:8000/`
- **Interactive Swagger UI:** `http://127.0.0.1:8000/docs`
- **API Base URL:** `http://127.0.0.1:8000/api/v1`
- **Health Check:** `http://127.0.0.1:8000/health`

## Resources

- `/api/v1/characters` — 60 characters with numeric IDs (`1 = Gon`, `2 = Killua`, …), search (`?q=`), filters, plus `/{id}/full-profile`, `/{id}/abilities`, `/{id}/affiliations`, `/{id}/battles`, `/{id}/stats`, and `/random`
- `/api/v1/nen-types` — 6 Nen types with exact hexagon affinity % and water divination tests
- `/api/v1/nen-techniques` — 11 Basic & Advanced techniques
- `/api/v1/nen-abilities` — 58 Hatsu abilities linked to users & Nen types
- `/api/v1/greed-island-cards` — 104 cards (all 100 canonical Specified Slot cards `000–099` + 4 iconic Spell cards) with numbers, ranks (`SS–F`), categories & effects
- `/api/v1/affiliations` — 6 major factions (Phantom Troupe, Zoldycks, Hunter Association, Zodiacs, Chimera Ants, Nostrade Family)
- `/api/v1/battles` — 15 iconic battles linked to arcs, locations & participants
- `/api/v1/locations` — 10 major locations
- `/api/v1/arcs` — All 8 canonical story arcs (`/{id}/episodes` returns arc episodes)
- `/api/v1/episodes` — All 148 Hunter × Hunter (2011) episodes with air dates, Japanese titles, synopses & linked `arc_id`

## Consistent Response Shape

- Paginated lists return: `{ "data": [...], "meta": { ... }, "links": { ... } }`
- Search parameter everywhere: `?q=`
- All IDs are integers (`GET /api/v1/characters/2` → Killua Zoldyck)

## Run Tests

```sh
pip install -r requirements-dev.txt
pytest -v
```

## Free Hosting (Render)

1. Push `hxh-api` to GitHub.
2. Create a **Web Service** on [Render](https://render.com).
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## License

Code is licensed under the [MIT License](LICENSE). *Hunter × Hunter* was created by Yoshihiro Togashi — this is a fan-made project and claims no ownership of the original characters, data, or artwork.
