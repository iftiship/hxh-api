import json
import math
import random
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from models import (
    Affiliation,
    Arc,
    Battle,
    Character,
    CharacterFullProfile,
    CharacterStats,
    Episode,
    GreedIslandCard,
    Location,
    NenAbility,
    NenTechnique,
    NenType,
    PaginatedResponse,
    PaginationLinks,
    PaginationMeta,
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
STATIC_DIR = BASE_DIR / "static"
APP_VERSION = "1.2.0"


def load_json(filename: str) -> list[dict]:
    with open(DATA_DIR / filename, encoding="utf-8") as f:
        return json.load(f)


CHARACTERS = load_json("characters.json")
NEN_TYPES = load_json("nen_types.json")
NEN_TECHNIQUES = load_json("nen_techniques.json")
NEN_ABILITIES = load_json("nen_abilities.json")
GREED_ISLAND_CARDS = load_json("greed_island_cards.json")
AFFILIATIONS = load_json("affiliations.json")
BATTLES = load_json("battles.json")
LOCATIONS = load_json("locations.json")
ARCS = load_json("arcs.json")
EPISODES = load_json("episodes.json")

CHAR_MAP = {c["id"]: c for c in CHARACTERS}
NEN_TYPE_MAP = {n["id"]: n for n in NEN_TYPES}
ABILITY_MAP = {a["id"]: a for a in NEN_ABILITIES}
AFF_MAP = {a["id"]: a for a in AFFILIATIONS}
BATTLE_MAP = {b["id"]: b for b in BATTLES}
LOC_MAP = {l["id"]: l for l in LOCATIONS}
ARC_MAP = {a["id"]: a for a in ARCS}
EPISODE_MAP = {e["episode_number"]: e for e in EPISODES}


def paginate(items: list[dict], page: int, per_page: int, request: Request) -> dict:
    total = len(items)
    last_page = max(1, math.ceil(total / per_page))
    page = max(1, min(page, last_page)) if total > 0 else 1
    start = (page - 1) * per_page
    end = start + per_page
    sliced = items[start:end]

    def link_for(p: int) -> str:
        return str(request.url.include_query_params(page=p, per_page=per_page))

    return {
        "data": sliced,
        "meta": PaginationMeta(
            current_page=page,
            per_page=per_page,
            total=total,
            last_page=last_page,
            from_item=start + 1 if sliced else 0,
            to_item=start + len(sliced) if sliced else 0,
        ),
        "links": PaginationLinks(
            first=link_for(1),
            last=link_for(last_page),
            prev=link_for(page - 1) if page > 1 else None,
            next=link_for(page + 1) if page < last_page else None,
        ),
    }


def get_character_or_404(character_id: int) -> dict:
    char = CHAR_MAP.get(character_id)
    if not char:
        raise HTTPException(status_code=404, detail=f"Character with id {character_id} not found")
    return char


def build_stats(char: dict) -> dict:
    return {
        "character_id": char["id"],
        "character_name": char["name"],
        "total_aliases": len(char.get("aliases", [])),
        "total_affiliations": len(char.get("affiliation_ids", [])),
        "total_abilities": len(char.get("ability_ids", [])),
        "total_battles": len(char.get("battle_ids", [])),
        "has_secondary_nen_type": char.get("secondary_nen_type_id") is not None,
    }


app = FastAPI(
    title="Hunter × Hunter API",
    description="A clean, fast, relational REST API for the Hunter × Hunter universe — characters, Nen types & techniques, Hatsu abilities, Greed Island cards, affiliations, battles, locations, and story arcs.",
    version=APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_cache_headers(request: Request, call_next):
    response = await call_next(request)
    if request.method in ("GET", "HEAD") and response.status_code == 200:
        path = request.url.path
        if path == "/health" or path == "/api/v1/characters/random":
            response.headers["Cache-Control"] = "no-store"
        elif path.startswith("/api/v1"):
            response.headers["Cache-Control"] = "public, max-age=3600"
    return response


v1 = APIRouter(prefix="/api/v1")


# ─── Overview & Health ────────────────────────────────────────────────────────

@app.api_route("/health", methods=["GET", "HEAD"], tags=["General"])
def health():
    return {"status": "ok", "version": APP_VERSION}


@v1.get("", tags=["General"])
@v1.get("/", tags=["General"])
def api_root():
    return {
        "name": "Hunter × Hunter API",
        "version": APP_VERSION,
        "auth_required": False,
        "docs": "/docs",
        "counts": {
            "characters": len(CHARACTERS),
            "nen_types": len(NEN_TYPES),
            "nen_techniques": len(NEN_TECHNIQUES),
            "nen_abilities": len(NEN_ABILITIES),
            "greed_island_cards": len(GREED_ISLAND_CARDS),
            "affiliations": len(AFFILIATIONS),
            "battles": len(BATTLES),
            "locations": len(LOCATIONS),
            "arcs": len(ARCS),
            "episodes": len(EPISODES),
        },
        "endpoints": [
            "/api/v1/characters",
            "/api/v1/characters/{id}",
            "/api/v1/characters/{id}/full-profile",
            "/api/v1/characters/{id}/abilities",
            "/api/v1/characters/{id}/affiliations",
            "/api/v1/characters/{id}/battles",
            "/api/v1/characters/{id}/stats",
            "/api/v1/characters/random",
            "/api/v1/characters/search?q=",
            "/api/v1/nen-types",
            "/api/v1/nen-techniques",
            "/api/v1/nen-abilities",
            "/api/v1/greed-island-cards",
            "/api/v1/affiliations",
            "/api/v1/battles",
            "/api/v1/locations",
            "/api/v1/arcs",
            "/api/v1/arcs/{id}/episodes",
            "/api/v1/episodes",
            "/api/v1/episodes/{episode_number}",
        ],
    }


# ─── Characters ───────────────────────────────────────────────────────────────

@v1.get("/characters", response_model=PaginatedResponse[Character], tags=["Characters"])
def list_characters(
    request: Request,
    page: int = Query(1, ge=1),
    per_page: int = Query(12, ge=1, le=100),
    q: Optional[str] = Query(None, description="Search by name or alias"),
    nen_type_id: Optional[int] = Query(None, description="Filter by Nen type ID (1-6)"),
    status: Optional[str] = Query(None, description="Filter by status (e.g. Alive, Deceased)"),
    affiliation_id: Optional[int] = Query(None, description="Filter by affiliation ID"),
    arc_id: Optional[int] = Query(None, description="Filter by first appearance arc ID"),
):
    results = CHARACTERS
    if q:
        ql = q.lower()
        results = [
            c for c in results
            if ql in c["name"].lower()
            or ql in c.get("occupation", "").lower()
            or any(ql in a.lower() for a in c.get("aliases", []))
        ]
    if nen_type_id is not None:
        results = [
            c for c in results
            if c["nen_type_id"] == nen_type_id or c.get("secondary_nen_type_id") == nen_type_id
        ]
    if status:
        sl = status.lower()
        results = [c for c in results if sl in c["status"].lower()]
    if affiliation_id is not None:
        results = [c for c in results if affiliation_id in c.get("affiliation_ids", [])]
    if arc_id is not None:
        results = [c for c in results if c["first_arc_id"] == arc_id]

    return paginate(results, page, per_page, request)


@v1.get("/characters/search", response_model=list[Character], tags=["Characters"])
def search_characters(q: str = Query(..., min_length=1, description="Search query")):
    ql = q.lower()
    return [
        c for c in CHARACTERS
        if ql in c["name"].lower()
        or ql in c.get("occupation", "").lower()
        or any(ql in a.lower() for a in c.get("aliases", []))
    ]


@v1.get("/characters/random", response_model=Character, tags=["Characters"])
def random_character():
    return random.choice(CHARACTERS)


@v1.get("/characters/filter/nen-type/{nen_type_id}", response_model=list[Character], tags=["Characters"])
def filter_characters_by_nen(nen_type_id: int):
    return [
        c for c in CHARACTERS
        if c["nen_type_id"] == nen_type_id or c.get("secondary_nen_type_id") == nen_type_id
    ]


@v1.get("/characters/filter/status/{status}", response_model=list[Character], tags=["Characters"])
def filter_characters_by_status(status: str):
    sl = status.lower()
    return [c for c in CHARACTERS if sl in c["status"].lower()]


@v1.get("/characters/filter/affiliation/{affiliation_id}", response_model=list[Character], tags=["Characters"])
def filter_characters_by_affiliation(affiliation_id: int):
    return [c for c in CHARACTERS if affiliation_id in c.get("affiliation_ids", [])]


@v1.get("/characters/filter/arc/{arc_id}", response_model=list[Character], tags=["Characters"])
def filter_characters_by_arc(arc_id: int):
    return [c for c in CHARACTERS if c["first_arc_id"] == arc_id]


@v1.get("/characters/{character_id}", response_model=Character, tags=["Characters"])
def get_character(character_id: int):
    return get_character_or_404(character_id)


@v1.get("/characters/{character_id}/abilities", response_model=list[NenAbility], tags=["Characters"])
def get_character_abilities(character_id: int):
    char = get_character_or_404(character_id)
    return [ABILITY_MAP[i] for i in char.get("ability_ids", []) if i in ABILITY_MAP]


@v1.get("/characters/{character_id}/affiliations", response_model=list[Affiliation], tags=["Characters"])
def get_character_affiliations(character_id: int):
    char = get_character_or_404(character_id)
    return [AFF_MAP[i] for i in char.get("affiliation_ids", []) if i in AFF_MAP]


@v1.get("/characters/{character_id}/battles", response_model=list[Battle], tags=["Characters"])
def get_character_battles(character_id: int):
    char = get_character_or_404(character_id)
    return [BATTLE_MAP[i] for i in char.get("battle_ids", []) if i in BATTLE_MAP]


@v1.get("/characters/{character_id}/stats", response_model=CharacterStats, tags=["Characters"])
def get_character_stats(character_id: int):
    return build_stats(get_character_or_404(character_id))


@v1.get("/characters/{character_id}/full-profile", response_model=CharacterFullProfile, tags=["Characters"])
def get_character_full_profile(character_id: int):
    char = get_character_or_404(character_id)
    sec_id = char.get("secondary_nen_type_id")
    return {
        **char,
        "nen_type": NEN_TYPE_MAP[char["nen_type_id"]],
        "secondary_nen_type": NEN_TYPE_MAP.get(sec_id) if sec_id else None,
        "affiliations": [AFF_MAP[i] for i in char.get("affiliation_ids", []) if i in AFF_MAP],
        "abilities": [ABILITY_MAP[i] for i in char.get("ability_ids", []) if i in ABILITY_MAP],
        "battles": [BATTLE_MAP[i] for i in char.get("battle_ids", []) if i in BATTLE_MAP],
        "first_arc": ARC_MAP[char["first_arc_id"]],
        "stats": build_stats(char),
    }


# ─── Nen Types ────────────────────────────────────────────────────────────────

@v1.get("/nen-types", response_model=list[NenType], tags=["Nen Types"])
def list_nen_types():
    return NEN_TYPES


@v1.get("/nen-types/{nen_type_id}", response_model=NenType, tags=["Nen Types"])
def get_nen_type(nen_type_id: int):
    item = NEN_TYPE_MAP.get(nen_type_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Nen type with id {nen_type_id} not found")
    return item


# ─── Nen Techniques ───────────────────────────────────────────────────────────

@v1.get("/nen-techniques", response_model=list[NenTechnique], tags=["Nen Techniques"])
def list_nen_techniques(
    tier: Optional[str] = Query(None, description="Filter by tier: Basic or Advanced"),
    q: Optional[str] = Query(None, description="Search technique name or description"),
):
    results = NEN_TECHNIQUES
    if tier:
        results = [t for t in results if t["tier"].lower() == tier.lower()]
    if q:
        ql = q.lower()
        results = [t for t in results if ql in t["name"].lower() or ql in t["description"].lower()]
    return results


@v1.get("/nen-techniques/{technique_id}", response_model=NenTechnique, tags=["Nen Techniques"])
def get_nen_technique(technique_id: int):
    for t in NEN_TECHNIQUES:
        if t["id"] == technique_id:
            return t
    raise HTTPException(status_code=404, detail=f"Nen technique with id {technique_id} not found")


# ─── Nen Abilities ────────────────────────────────────────────────────────────

@v1.get("/nen-abilities", response_model=PaginatedResponse[NenAbility], tags=["Nen Abilities"])
def list_nen_abilities(
    request: Request,
    page: int = Query(1, ge=1),
    per_page: int = Query(12, ge=1, le=100),
    q: Optional[str] = Query(None, description="Search ability name or description"),
    nen_type_id: Optional[int] = Query(None, description="Filter by Nen type ID"),
    user_id: Optional[int] = Query(None, description="Filter by user character ID"),
):
    results = NEN_ABILITIES
    if q:
        ql = q.lower()
        results = [a for a in results if ql in a["name"].lower() or ql in a["description"].lower()]
    if nen_type_id is not None:
        results = [a for a in results if nen_type_id in a["nen_type_ids"]]
    if user_id is not None:
        results = [a for a in results if user_id in a["user_ids"]]
    return paginate(results, page, per_page, request)


@v1.get("/nen-abilities/{ability_id}", response_model=NenAbility, tags=["Nen Abilities"])
def get_nen_ability(ability_id: int):
    item = ABILITY_MAP.get(ability_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Nen ability with id {ability_id} not found")
    return item


# ─── Greed Island Cards ───────────────────────────────────────────────────────

@v1.get("/greed-island-cards", response_model=PaginatedResponse[GreedIslandCard], tags=["Greed Island Cards"])
def list_greed_island_cards(
    request: Request,
    page: int = Query(1, ge=1),
    per_page: int = Query(12, ge=1, le=100),
    q: Optional[str] = Query(None, description="Search card name, number, or effect"),
    rank: Optional[str] = Query(None, description="Filter by rank (SS, S, A, B, D, E, F)"),
    category: Optional[str] = Query(None, description="Filter by category (Specified Slot, Spell)"),
):
    results = GREED_ISLAND_CARDS
    if q:
        ql = q.lower()
        results = [
            c for c in results
            if ql in c["name"].lower() or ql in c["card_number"] or ql in c["effect"].lower()
        ]
    if rank:
        results = [c for c in results if c["rank"].lower() == rank.lower()]
    if category:
        results = [c for c in results if category.lower() in c["category"].lower()]
    return paginate(results, page, per_page, request)


@v1.get("/greed-island-cards/{card_id}", response_model=GreedIslandCard, tags=["Greed Island Cards"])
def get_greed_island_card(card_id: int):
    for c in GREED_ISLAND_CARDS:
        if c["id"] == card_id:
            return c
    raise HTTPException(status_code=404, detail=f"Greed Island card with id {card_id} not found")


# ─── Affiliations ─────────────────────────────────────────────────────────────

@v1.get("/affiliations", response_model=list[Affiliation], tags=["Affiliations"])
def list_affiliations(q: Optional[str] = Query(None, description="Search affiliation name")):
    if q:
        ql = q.lower()
        return [
            a for a in AFFILIATIONS
            if ql in a["name"].lower() or any(ql in al.lower() for al in a.get("aliases", []))
        ]
    return AFFILIATIONS


@v1.get("/affiliations/{affiliation_id}", response_model=Affiliation, tags=["Affiliations"])
def get_affiliation(affiliation_id: int):
    item = AFF_MAP.get(affiliation_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Affiliation with id {affiliation_id} not found")
    return item


# ─── Battles ──────────────────────────────────────────────────────────────────

@v1.get("/battles", response_model=PaginatedResponse[Battle], tags=["Battles"])
def list_battles(
    request: Request,
    page: int = Query(1, ge=1),
    per_page: int = Query(12, ge=1, le=100),
    q: Optional[str] = Query(None, description="Search battle name or summary"),
    arc_id: Optional[int] = Query(None, description="Filter by arc ID"),
):
    results = BATTLES
    if q:
        ql = q.lower()
        results = [b for b in results if ql in b["name"].lower() or ql in b["summary"].lower()]
    if arc_id is not None:
        results = [b for b in results if b["arc_id"] == arc_id]
    return paginate(results, page, per_page, request)


@v1.get("/battles/{battle_id}", response_model=Battle, tags=["Battles"])
def get_battle(battle_id: int):
    item = BATTLE_MAP.get(battle_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Battle with id {battle_id} not found")
    return item


# ─── Locations ────────────────────────────────────────────────────────────────

@v1.get("/locations", response_model=list[Location], tags=["Locations"])
def list_locations(q: Optional[str] = Query(None, description="Search location name or region")):
    if q:
        ql = q.lower()
        return [
            l for l in LOCATIONS
            if ql in l["name"].lower() or ql in l["region"].lower() or ql in l["description"].lower()
        ]
    return LOCATIONS


@v1.get("/locations/{location_id}", response_model=Location, tags=["Locations"])
def get_location(location_id: int):
    item = LOC_MAP.get(location_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Location with id {location_id} not found")
    return item


# ─── Arcs ─────────────────────────────────────────────────────────────────────

@v1.get("/arcs", response_model=list[Arc], tags=["Arcs"])
def list_arcs(q: Optional[str] = Query(None, description="Search arc name or summary")):
    if q:
        ql = q.lower()
        return [a for a in ARCS if ql in a["name"].lower() or ql in a["summary"].lower()]
    return ARCS


@v1.get("/arcs/{arc_id}", response_model=Arc, tags=["Arcs"])
def get_arc(arc_id: int):
    item = ARC_MAP.get(arc_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Arc with id {arc_id} not found")
    return item


@v1.get("/arcs/{arc_id}/episodes", response_model=list[Episode], tags=["Arcs"])
def get_arc_episodes(arc_id: int):
    if arc_id not in ARC_MAP:
        raise HTTPException(status_code=404, detail=f"Arc with id {arc_id} not found")
    return [e for e in EPISODES if e["arc_id"] == arc_id]


# ─── Episodes ─────────────────────────────────────────────────────────────────

@v1.get("/episodes", response_model=PaginatedResponse[Episode], tags=["Episodes"])
def list_episodes(
    request: Request,
    page: int = Query(1, ge=1),
    per_page: int = Query(12, ge=1, le=100),
    q: Optional[str] = Query(None, description="Search episode title or synopsis"),
    arc_id: Optional[int] = Query(None, description="Filter by arc ID (1-8)"),
):
    results = EPISODES
    if q:
        ql = q.lower()
        results = [
            e for e in results
            if ql in e["title"].lower()
            or ql in e.get("japanese_title", "").lower()
            or ql in e.get("synopsis", "").lower()
        ]
    if arc_id is not None:
        results = [e for e in results if e["arc_id"] == arc_id]
    return paginate(results, page, per_page, request)


@v1.get("/episodes/{episode_number}", response_model=Episode, tags=["Episodes"])
def get_episode(episode_number: int):
    item = EPISODE_MAP.get(episode_number)
    if not item:
        raise HTTPException(status_code=404, detail=f"Episode {episode_number} not found")
    return item


app.include_router(v1)

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/", include_in_schema=False)
def serve_portal():
    index_file = STATIC_DIR / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return {"name": "Hunter × Hunter API", "version": APP_VERSION, "docs": "/docs", "api": "/api/v1"}
