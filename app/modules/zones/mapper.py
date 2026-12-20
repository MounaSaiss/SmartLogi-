from app.modules.zones.models import Zone
from app.modules.zones.schemas import ZoneCreate, ZoneResponse


class ZoneMapper:

    @staticmethod
    def to_entity(data: ZoneCreate) -> Zone:
        return Zone(nom=data.nom, code_postal=data.code_postal)

    @staticmethod
    def to_response(zone: Zone) -> ZoneResponse:
        return ZoneResponse.model_validate(zone)