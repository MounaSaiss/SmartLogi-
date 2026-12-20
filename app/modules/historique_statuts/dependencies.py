from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.historique_statuts.repository import HistoriqueStatutRepository
from app.modules.historique_statuts.service_impl import HistoriqueStatutServiceImpl


def get_historique_statut_service(db: Session = Depends(get_db)):
    repository = HistoriqueStatutRepository(db)
    return HistoriqueStatutServiceImpl(repository)