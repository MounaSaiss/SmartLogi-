
from app.modules.destinataires.service import DestinataireService
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.mapper import DestinataireMapper
from app.core.exceptions import ResourceNotFoundException


class DestinataireServiceImpl(DestinataireService):

    def __init__(self, repository: DestinataireRepository):
        self.repository = repository

    def get_all_destinataires(self):
        destinataires = self.repository.get_all()
        return [DestinataireMapper.to_response(d) for d in destinataires]

    def get_destinataire_by_id(self, destinataire_id):
        destinataire = self.repository.get_by_id(destinataire_id)

        if not destinataire:
            raise ResourceNotFoundException("Destinataire introuvable", 404)

        return DestinataireMapper.to_response(destinataire)

    def create_destinataire(self, data):
        destinataire = DestinataireMapper.to_entity(data)
        created_destinataire = self.repository.create(destinataire)
        return DestinataireMapper.to_response(created_destinataire)
