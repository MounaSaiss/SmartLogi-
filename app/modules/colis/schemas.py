
from pydantic import BaseModel
from enum import Enum

class PrioriteColis(str, Enum):
    BASSE = "BASSE"
    NORMALE = "NORMALE"
    HAUTE = "HAUTE"


class StatutColis(str, Enum):
    CREE = "CREE"
    COLLECTE = "COLLECTE"
    EN_STOCK = "EN_STOCK"
    EN_TRANSIT = "EN_TRANSIT"
    LIVRE = "LIVRE"

class ColisCreate(BaseModel):
    reference: str
    description: str
    adresse_livraison: str
    priorite: PrioriteColis = PrioriteColis.NORMALE
    client_expediteur_id: int
    destinataire_id: int
    livreur_id: int | None = None
    zone_id: int


class ColisResponse(BaseModel):
    id: int
    reference: str
    description: str
    adresse_livraison: str
    priorite: PrioriteColis
    statut: StatutColis
    client_expediteur_id: int
    destinataire_id: int
    livreur_id: int | None
    zone_id: int

    class Config:
        from_attributes = True
