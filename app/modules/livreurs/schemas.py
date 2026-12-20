
from pydantic import BaseModel


class LivreurCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str
    zone_id: int


class LivreurResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    zone_id: int

    class Config:
        from_attributes = True
