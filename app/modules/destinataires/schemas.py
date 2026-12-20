
from pydantic import BaseModel


class DestinataireCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str
    adresse: str
    ville: str


class DestinataireResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    adresse: str
    ville: str

    class Config:
        from_attributes = True
