
from sqlalchemy.orm import Session
from app.modules.colis.models import Colis


class ColisRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Colis).all()

    def get_by_id(self, colis_id):
        return self.db.query(Colis).filter(
            Colis.id == colis_id
        ).first()

    def create(self, colis):
        self.db.add(colis)
        self.db.commit()
        self.db.refresh(colis)
        return colis

    def update(self, colis: Colis, nouveau_statut: str):
        colis.statut = nouveau_statut
        self.db.flush()
        return colis
    
    def get_last_colis(self):
        return (
            self.db.query(Colis)
            .order_by(Colis.id.desc())
            .first()
        )
        
#Affectation d'un livreur à un colis
    def assigner_livreur(self, colis: Colis, livreur_id: int):
        colis.livreur_id = livreur_id
        self.db.flush()
        return colis