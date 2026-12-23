import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import main
from models import (
    Affiliation,
    Arc,
    Battle,
    Character,
    CharacterFullProfile,
    Episode,
    GreedIslandCard,
    Location,
    NenAbility,
    NenTechnique,
    NenType,
)

client = TestClient(main.app)


# ─── General & Portal ────────────────────────────────────────────────────────

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["version"] == main.APP_VERSION
    assert r.headers["cache-control"] == "no-store"

    h = client.head("/health")
    assert h.status_code == 200
    assert h.headers["cache-control"] == "no-store"


def test_cache_control_headers():
    r = client.get("/api/v1/characters/1")
    assert r.status_code == 200
    assert r.headers["cache-control"] == "public, max-age=3600"

    rr = client.get("/api/v1/characters/random")
    assert rr.status_code == 200
    assert rr.headers["cache-control"] == "no-store"


def test_api_root_counts():
    r = client.get("/api/v1")
    assert r.status_code == 200
    body = r.json()
    assert body["auth_required"] is False
    counts = body["counts"]
    assert counts["characters"] == 60
    assert counts["nen_types"] == 6
    assert counts["nen_techniques"] == 11
    assert counts["nen_abilities"] == 58
    assert counts["greed_island_cards"] == 104
    assert counts["affiliations"] == 6
    assert counts["battles"] == 15
    assert counts["locations"] == 10
    assert counts["arcs"] == 8
    assert counts["episodes"] == 148


def test_portal_and_static_assets():
    assert client.get("/").status_code == 200
    assert "Hunter" in client.get("/").text
    assert client.get("/static/assets/favicon.svg").status_code == 200
    assert client.get("/static/assets/license-chip.svg").status_code == 200
    assert client.get("/docs").status_code == 200


# ─── Data Integrity & Foreign Keys ───────────────────────────────────────────

def test_all_datasets_match_pydantic_models():
    chars = [Character(**c) for c in main.CHARACTERS]
    nen_types = [NenType(**n) for n in main.NEN_TYPES]
    techs = [NenTechnique(**t) for t in main.NEN_TECHNIQUES]
    abilities = [NenAbility(**a) for a in main.NEN_ABILITIES]
    cards = [GreedIslandCard(**g) for g in main.GREED_ISLAND_CARDS]
    affs = [Affiliation(**a) for a in main.AFFILIATIONS]
    battles = [Battle(**b) for b in main.BATTLES]
    locs = [Location(**l) for l in main.LOCATIONS]
    arcs = [Arc(**a) for a in main.ARCS]
    episodes = [Episode(**e) for e in main.EPISODES]

    assert len({c.id for c in chars}) == 60
    assert len({e.episode_number for e in episodes}) == 148
    assert [e.episode_number for e in episodes] == list(range(1, 149))
    assert all(e.title.strip() for e in episodes)
    assert all(e.arc_id in main.ARC_MAP for e in episodes)

    for c in chars:
        assert c.nen_type_id in main.NEN_TYPE_MAP
        assert c.first_arc_id in main.ARC_MAP
        if c.secondary_nen_type_id is not None:
            assert c.secondary_nen_type_id in main.NEN_TYPE_MAP
        assert all(i in main.ABILITY_MAP for i in c.ability_ids)
        assert all(i in main.AFF_MAP for i in c.affiliation_ids)
        assert all(i in main.BATTLE_MAP for i in c.battle_ids)

    for a in abilities:
        assert all(uid in main.CHAR_MAP for uid in a.user_ids)
        assert all(nid in main.NEN_TYPE_MAP for nid in a.nen_type_ids)

    for b in battles:
        assert b.arc_id in main.ARC_MAP
        assert b.location_id in main.LOC_MAP
        assert all(pid in main.CHAR_MAP for pid in b.participant_ids)

    for aff in affs:
        if aff.leader_id is not None:
            assert aff.leader_id in main.CHAR_MAP
        assert all(mid in main.CHAR_MAP for mid in aff.member_ids)

    assert nen_types and techs and cards and locs and arcs


def test_bidirectional_foreign_keys():
    for c in main.CHARACTERS:
        cid = c["id"]
        for aid in c["ability_ids"]:
            assert cid in main.ABILITY_MAP[aid]["user_ids"], f"char {cid} -> ability {aid} missing reverse link"
        for aff_id in c["affiliation_ids"]:
            assert cid in main.AFF_MAP[aff_id]["member_ids"], f"char {cid} -> affiliation {aff_id} missing reverse link"
        for bid in c["battle_ids"]:
            assert cid in main.BATTLE_MAP[bid]["participant_ids"], f"char {cid} -> battle {bid} missing reverse link"

    for a in main.NEN_ABILITIES:
        for uid in a["user_ids"]:
            assert a["id"] in main.CHAR_MAP[uid]["ability_ids"], f"ability {a['id']} -> char {uid} missing reverse link"

    for aff in main.AFFILIATIONS:
        for mid in aff["member_ids"]:
            assert aff["id"] in main.CHAR_MAP[mid]["affiliation_ids"], f"affiliation {aff['id']} -> char {mid} missing reverse link"

    for b in main.BATTLES:
        for pid in b["participant_ids"]:
            assert b["id"] in main.CHAR_MAP[pid]["battle_ids"], f"battle {b['id']} -> char {pid} missing reverse link"


# ─── Characters & Sub-Resources ──────────────────────────────────────────────

def test_characters_pagination_envelope():
    r = client.get("/api/v1/characters?page=1&per_page=9")
    assert r.status_code == 200
    body = r.json()
    assert len(body["data"]) == 9
    assert body["meta"] == {
        "current_page": 1,
        "per_page": 9,
        "total": 60,
        "last_page": 7,
        "from_item": 1,
        "to_item": 9,
    }
    assert body["links"]["prev"] is None
    assert body["links"]["next"] is not None


def test_pagination_links_preserve_filters():
    r = client.get("/api/v1/episodes?arc_id=6&q=the&page=1&per_page=10")
    assert r.status_code == 200
    body = r.json()
    next_link = body["links"]["next"]
    assert next_link is not None
    assert "arc_id=6" in next_link
    assert "q=the" in next_link
    assert "page=2" in next_link
    assert "per_page=10" in next_link

    r2 = client.get(next_link)
    assert r2.status_code == 200
    body2 = r2.json()
    assert body2["meta"]["current_page"] == 2
    assert body2["meta"]["total"] == body["meta"]["total"]
    assert all(ep["arc_id"] == 6 for ep in body2["data"])


def test_character_by_id_and_full_profile():
    r = client.get("/api/v1/characters/2")
    assert r.status_code == 200
    assert r.json()["name"] == "Killua Zoldyck"

    fp = client.get("/api/v1/characters/2/full-profile")
    assert fp.status_code == 200
    validated = CharacterFullProfile(**fp.json())
    assert validated.nen_type.name == "Transmutation"
    assert len(validated.abilities) == 3

    for cid in main.CHAR_MAP:
        assert client.get(f"/api/v1/characters/{cid}/full-profile").status_code == 200


def test_character_subresources_and_filters():
    assert client.get("/api/v1/characters/random").status_code == 200
    assert len(client.get("/api/v1/characters/3/abilities").json()) == 4
    assert len(client.get("/api/v1/characters/2/affiliations").json()) == 2
    assert len(client.get("/api/v1/characters/1/battles").json()) == 5
    stats = client.get("/api/v1/characters/3/stats").json()
    assert stats["has_secondary_nen_type"] is True

    zoldycks = client.get("/api/v1/characters/search?q=zoldyck").json()
    assert len(zoldycks) == 11
    assert all(c["nen_type_id"] == 2 or c["secondary_nen_type_id"] == 2 for c in client.get("/api/v1/characters/filter/nen-type/2").json())
    assert all("deceased" in c["status"].lower() for c in client.get("/api/v1/characters/filter/status/deceased").json())
    assert len(client.get("/api/v1/characters/filter/affiliation/2").json()) == 15
    assert all(c["first_arc_id"] == 6 for c in client.get("/api/v1/characters/filter/arc/6").json())


# ─── Nen, Cards, World Resources ─────────────────────────────────────────────

def test_nen_endpoints():
    assert len(client.get("/api/v1/nen-types").json()) == 6
    assert client.get("/api/v1/nen-types/1").json()["name"] == "Enhancement"
    assert len(client.get("/api/v1/nen-techniques?tier=Basic").json()) == 4
    assert len(client.get("/api/v1/nen-techniques?tier=Advanced").json()) == 7
    assert client.get("/api/v1/nen-abilities/2").json()["name"] == "Godspeed"
    assert client.get("/api/v1/nen-abilities?q=bungee").json()["meta"]["total"] == 1


def test_world_and_cards_endpoints():
    assert client.get("/api/v1/greed-island-cards/18").json()["card_number"] == "017"
    specified = [c for c in main.GREED_ISLAND_CARDS if c["category"] == "Specified Slot"]
    assert [c["card_number"] for c in specified] == [f"{i:03d}" for i in range(100)]
    assert client.get("/api/v1/greed-island-cards?rank=SS").json()["meta"]["total"] == 5
    assert client.get("/api/v1/affiliations/2").json()["name"] == "Phantom Troupe"
    assert len(client.get("/api/v1/affiliations/6").json()["member_ids"]) == 3
    assert client.get("/api/v1/battles/7").json()["participant_ids"] == [11, 50]
    assert client.get("/api/v1/battles/8").json()["name"] == "Isaac Netero vs Meruem"
    assert client.get("/api/v1/battles?arc_id=6").json()["meta"]["total"] >= 5
    assert client.get("/api/v1/locations/6").json()["name"] == "Greed Island"
    assert len(client.get("/api/v1/arcs").json()) == 8


# ─── Episodes ────────────────────────────────────────────────────────────────

def test_episodes_list_search_and_arc_mapping():
    r = client.get("/api/v1/episodes?page=1&per_page=10")
    assert r.status_code == 200
    body = r.json()
    assert len(body["data"]) == 10
    assert body["meta"]["total"] == 148
    assert body["meta"]["last_page"] == 15

    ep131 = client.get("/api/v1/episodes/131")
    assert ep131.status_code == 200
    assert ep131.json()["arc_id"] == 6
    assert "Anger" in ep131.json()["title"]

    chimera_eps = client.get("/api/v1/arcs/6/episodes").json()
    assert len(chimera_eps) == 61
    assert chimera_eps[0]["episode_number"] == 76
    assert chimera_eps[-1]["episode_number"] == 136

    manga_only = client.get("/api/v1/arcs/8/episodes").json()
    assert manga_only == []

    search = client.get("/api/v1/episodes?q=departure").json()
    assert search["meta"]["total"] >= 1


# ─── 404 Error Handling ──────────────────────────────────────────────────────

def test_not_found_responses():
    for path in [
        "/api/v1/characters/999",
        "/api/v1/nen-types/99",
        "/api/v1/nen-techniques/99",
        "/api/v1/nen-abilities/999",
        "/api/v1/greed-island-cards/999",
        "/api/v1/affiliations/99",
        "/api/v1/battles/999",
        "/api/v1/locations/99",
        "/api/v1/arcs/99",
        "/api/v1/arcs/99/episodes",
        "/api/v1/episodes/999",
    ]:
        r = client.get(path)
        assert r.status_code == 404, f"Expected 404 for {path}, got {r.status_code}"
        assert "detail" in r.json()
