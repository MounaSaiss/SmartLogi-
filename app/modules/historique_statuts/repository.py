from sqlalchemy.orm import Session

from app.modules.historique_statuts.models import HistoriqueStatut


class HistoriqueStatutRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, historique: HistoriqueStatut):
        self.db.add(historique)
        self.db.commit()
        self.db.refresh(historique)
        return historique

    def get_by_colis_id(self, colis_id: int):
        return (
            self.db.query(HistoriqueStatut)
            .filter(HistoriqueStatut.colis_id == colis_id)
            .order_by(HistoriqueStatut.date_changement.asc())
            .all()
        )
        
    
    def add(self, historique: HistoriqueStatut):
        self.db.add(historique)
        self.db.flush()
        return historique