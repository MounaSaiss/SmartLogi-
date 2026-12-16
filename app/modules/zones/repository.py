from sqlalchemy.orm import Session
from app.modules.zones.models import Zone



class ZoneRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Zone).all()

    def get_by_id(self, zone_id):
        return self.db.query(Zone).filter(Zone.id == zone_id).first()

    def create(self, zone):
        self.db.add(zone)
        self.db.commit()
        self.db.refresh(zone)
        return zone