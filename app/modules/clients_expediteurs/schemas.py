
from pydantic import BaseModel


class ClientExpediteurCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str
    email: str
    adresse: str


class ClientExpediteurResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    email: str
    adresse: str

    class Config:
        from_attributes = True
