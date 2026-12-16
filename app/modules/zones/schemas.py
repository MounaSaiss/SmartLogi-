from pydantic import BaseModel

class ZoneCreate(BaseModel):
    nom: str
    code_postal: str



class ZoneResponse(BaseModel):
    id: int
    nom: str
    code_postal: str

    class Config:
        from_attributes = True