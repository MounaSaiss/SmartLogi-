
from app.modules.clients_expediteurs.service import ClientExpediteurService
from app.modules.clients_expediteurs.repository import ClientExpediteurRepository
from app.modules.clients_expediteurs.mapper import ClientExpediteurMapper
from app.core.exceptions import ResourceNotFoundException


class ClientExpediteurServiceImpl(ClientExpediteurService):

    def __init__(self, repository: ClientExpediteurRepository):
        self.repository = repository

    def get_all_clients(self):
        clients = self.repository.get_all()
        return [ClientExpediteurMapper.to_response(c) for c in clients]

    def get_client_by_id(self, client_id):
        client = self.repository.get_by_id(client_id)

        if not client:
            raise ResourceNotFoundException("Client expéditeur introuvable", 404)

        return ClientExpediteurMapper.to_response(client)

    def create_client(self, data):
        client = ClientExpediteurMapper.to_entity(data)
        created_client = self.repository.create(client)
        return ClientExpediteurMapper.to_response(created_client)
