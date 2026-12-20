from sqlalchemy.orm import Session
from app.modules.livreurs.models import Livreur


class LivreurRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Livreur).all()

    def get_by_id(self, livreur_id):
        return self.db.query(Livreur).filter(
            Livreur.id == livreur_id
        ).first()

    def create(self, livreur):
        self.db.add(livreur)
        self.db.commit()
        self.db.refresh(livreur)
        return livreur
