from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict
from enum import Enum
from decimal import Decimal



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
    description: str
    poids: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    adresse_livraison: str
    ville_destination: str = Field(min_length=2, max_length=100)
    priorite: PrioriteColis = PrioriteColis.NORMALE
    client_expediteur_id: int
    destinataire_id: int
    livreur_id: int | None = None
    zone_id: int


class ColisResponse(BaseModel):
    id: int
    reference: str
    description: str
    poids: Decimal
    ville_destination: str
    date_creation: datetime
    chemin_preuve_livraison: str | None
    adresse_livraison: str
    priorite: PrioriteColis
    statut: StatutColis
    client_expediteur_id: int
    destinataire_id: int
    livreur_id: int | None
    zone_id: int

    model_config = ConfigDict(from_attributes=True)


class ColisAffectation(BaseModel):
    livreur_id: int = Field(gt=0)
    
    

class ColisUpdate(BaseModel):
    description: str | None = None
    poids: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=10,
        decimal_places=2
    )
    adresse_livraison: str | None = None
    ville_destination: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )
    destinataire_id: int | None = None
    zone_id: int | None = None