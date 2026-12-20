
from app.modules.clients_expediteurs.models import ClientExpediteur
from app.modules.clients_expediteurs.schemas import (
    ClientExpediteurCreate,
    ClientExpediteurResponse
)


class ClientExpediteurMapper:

    @staticmethod
    def to_entity(data: ClientExpediteurCreate) -> ClientExpediteur:
        return ClientExpediteur(
            nom=data.nom,
            prenom=data.prenom,
            telephone=data.telephone,
            email=data.email,
            adresse=data.adresse
        )

    @staticmethod
    def to_response(client: ClientExpediteur) -> ClientExpediteurResponse:
        return ClientExpediteurResponse.model_validate(client)
