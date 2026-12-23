
from sqlalchemy.orm import Session

from app.modules.users.models import Utilisateur


class UtilisateurRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Utilisateur).all()

    def get_by_id(self, utilisateur_id: int):
        return self.db.query(Utilisateur).filter(
            Utilisateur.id == utilisateur_id
        ).first()

    def get_by_email(self, email: str):
        return self.db.query(Utilisateur).filter(
            Utilisateur.email == email
        ).first()

    def create(self, utilisateur: Utilisateur):
        self.db.add(utilisateur)
        self.db.flush()
        return utilisateur

    def delete(self, utilisateur: Utilisateur):
        self.db.delete(utilisateur)
        self.db.flush()
