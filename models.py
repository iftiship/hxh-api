from typing import Any, Generic, Optional, TypeVar
from pydantic import BaseModel

T = TypeVar("T")


class PaginationMeta(BaseModel):
    current_page: int
    per_page: int
    total: int
    last_page: int
    from_item: int
    to_item: int


class PaginationLinks(BaseModel):
    first: str
    last: str
    prev: Optional[str] = None
    next: Optional[str] = None


class PaginatedResponse(BaseModel, Generic[T]):
    data: list[T]
    meta: PaginationMeta
    links: PaginationLinks


class NenType(BaseModel):
    id: int
    name: str
    japanese_name: str
    color: str
    description: str
    personality_trait: str
    water_divination: str
    affinities: dict[str, int]


class NenTechnique(BaseModel):
    id: int
    name: str
    japanese_name: str
    tier: str
    description: str


class NenAbility(BaseModel):
    id: int
    name: str
    user_ids: list[int]
    nen_type_ids: list[int]
    restriction: str
    description: str


class GreedIslandCard(BaseModel):
    id: int
    card_number: str
    name: str
    rank: str
    category: str
    effect: str


class Affiliation(BaseModel):
    id: int
    name: str
    aliases: list[str]
    type: str
    leader_id: Optional[int] = None
    base: str
    member_ids: list[int]
    description: str


class Battle(BaseModel):
    id: int
    name: str
    arc_id: int
    location_id: int
    participant_ids: list[int]
    winner: str
    result: str
    summary: str


class Location(BaseModel):
    id: int
    name: str
    region: str
    arc_ids: list[int]
    description: str


class Arc(BaseModel):
    id: int
    name: str
    order: int
    episodes_2011: str
    chapters: str
    location_ids: list[int]
    main_antagonist_ids: list[int]
    summary: str


class Episode(BaseModel):
    id: int
    episode_number: int
    title: str
    japanese_title: str
    arc_id: int
    aired: Optional[str] = None
    duration_minutes: int
    synopsis: str


class Character(BaseModel):
    id: int
    name: str
    japanese_name: str
    aliases: list[str]
    status: str
    gender: str
    age: str
    birthday: str
    height: str
    nen_type_id: int
    secondary_nen_type_id: Optional[int] = None
    occupation: str
    affiliation_ids: list[int]
    ability_ids: list[int]
    battle_ids: list[int]
    first_arc_id: int
    anime_debut: str
    manga_debut: str
    summary: str
    quote: str


class CharacterStats(BaseModel):
    character_id: int
    character_name: str
    total_aliases: int
    total_affiliations: int
    total_abilities: int
    total_battles: int
    has_secondary_nen_type: bool


class CharacterFullProfile(Character):
    nen_type: NenType
    secondary_nen_type: Optional[NenType] = None
    affiliations: list[Affiliation]
    abilities: list[NenAbility]
    battles: list[Battle]
    first_arc: Arc
    stats: CharacterStats