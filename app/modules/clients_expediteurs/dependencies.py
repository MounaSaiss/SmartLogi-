
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.clients_expediteurs.repository import ClientExpediteurRepository
from app.modules.clients_expediteurs.service_impl import ClientExpediteurServiceImpl


def get_client_expediteur_service(db: Session = Depends(get_db)):
    repository = ClientExpediteurRepository(db)
    return ClientExpediteurServiceImpl(repository)
