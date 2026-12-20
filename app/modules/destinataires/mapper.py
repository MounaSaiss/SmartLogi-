
from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse
)


class DestinataireMapper:

    @staticmethod
    def to_entity(data: DestinataireCreate) -> Destinataire:
        return Destinataire(
            nom=data.nom,
            prenom=data.prenom,
            telephone=data.telephone,
            adresse=data.adresse,
            ville=data.ville
        )

    @staticmethod
    def to_response(destinataire: Destinataire) -> DestinataireResponse:
        return DestinataireResponse.model_validate(destinataire)
