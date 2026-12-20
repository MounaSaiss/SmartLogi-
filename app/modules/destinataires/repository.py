
from sqlalchemy.orm import Session
from app.modules.destinataires.models import Destinataire


class DestinataireRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Destinataire).all()

    def get_by_id(self, destinataire_id):
        return self.db.query(Destinataire).filter(
            Destinataire.id == destinataire_id
        ).first()

    def create(self, destinataire):
        self.db.add(destinataire)
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire
