
from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict, Field


class UtilisateurCreate(BaseModel):
    email: EmailStr
    mot_de_passe: str = Field(min_length=8)
    role: str

    livreur_id: int | None = None
    client_expediteur_id: int | None = None


class UtilisateurResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    livreur_id: int | None = None
    client_expediteur_id: int | None = None
    date_creation: datetime

    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    email: EmailStr
    mot_de_passe: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
