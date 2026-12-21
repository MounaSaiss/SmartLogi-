from datetime import datetime
from pydantic import BaseModel, ConfigDict


class HistoriqueStatutResponse(BaseModel):
    id: int
    colis_id: int
    ancien_statut: str
    nouveau_statut: str
    commentaire: str | None = None
    date_changement: datetime
    

    model_config = ConfigDict(from_attributes=True)