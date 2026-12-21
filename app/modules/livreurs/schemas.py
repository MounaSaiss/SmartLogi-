from pydantic import BaseModel, ConfigDict


class LivreurCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str
    vehicule: str
    zone_id: int


class LivreurResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    vehicule: str
    zone_id: int

    model_config = ConfigDict(from_attributes=True)