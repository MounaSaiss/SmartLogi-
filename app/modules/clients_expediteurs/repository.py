
from sqlalchemy.orm import Session
from app.modules.clients_expediteurs.models import ClientExpediteur


class ClientExpediteurRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(ClientExpediteur).all()

    def get_by_id(self, client_id):
        return self.db.query(ClientExpediteur).filter(
            ClientExpediteur.id == client_id
        ).first()

    def create(self, client):
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)
        return client
