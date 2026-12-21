
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.colis.repository import ColisRepository
from app.modules.colis.service_impl import ColisServiceImpl
from app.modules.historique_statuts.repository import HistoriqueStatutRepository
from app.modules.livreurs.repository import LivreurRepository

def get_colis_service(db: Session = Depends(get_db)):
    repository = ColisRepository(db)
    historique_repository = HistoriqueStatutRepository(db)
    livreur_repository = LivreurRepository(db)

    return ColisServiceImpl(
    repository,
    historique_repository,
    livreur_repository
    )
