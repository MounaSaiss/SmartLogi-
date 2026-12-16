from app.modules.zones.service import ZoneService
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.models import Zone
from app.core.exceptions import ResourceNotFoundException


class ZoneServiceImpl(ZoneService):


    def __init__(self, repository: ZoneRepository):
        self.repository = repository

    def get_all_zones(self):
        return self.repository.get_all()

    def get_zone_by_id(self, zone_id):
        zone = self.repository.get_by_id(zone_id)

        if not zone:
            raise ResourceNotFoundException("Zone introuvable", 404)

        return zone

    def create_zone(self, zone_data):
        zone = Zone(
            nom=zone_data.nom,
            code_postal=zone_data.code_postal
        )

        return self.repository.create(zone)