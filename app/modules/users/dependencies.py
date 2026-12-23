
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.users.repository import UtilisateurRepository
from app.modules.users.service_impl import UtilisateurServiceImpl


def get_utilisateur_service(
    db: Session = Depends(get_db)
):
    repository = UtilisateurRepository(db)

    return UtilisateurServiceImpl(repository)
