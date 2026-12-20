
from app.modules.colis.service import ColisService
from app.modules.colis.repository import ColisRepository
from app.modules.colis.mapper import ColisMapper
from app.core.exceptions import ResourceNotFoundException


class ColisServiceImpl(ColisService):

    def __init__(self, repository: ColisRepository):
        self.repository = repository

    def get_all_colis(self):
        colis = self.repository.get_all()
        return [ColisMapper.to_response(c) for c in colis]

    def get_colis_by_id(self, colis_id):
        colis = self.repository.get_by_id(colis_id)

        if not colis:
            raise ResourceNotFoundException("Colis introuvable", 404)

        return ColisMapper.to_response(colis)

    def create_colis(self, data):
        colis = ColisMapper.to_entity(data)
        created_colis = self.repository.create(colis)
        return ColisMapper.to_response(created_colis)
