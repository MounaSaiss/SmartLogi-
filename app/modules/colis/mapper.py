
from app.modules.colis.models import Colis
from app.modules.colis.schemas import ColisCreate, ColisResponse


class ColisMapper:

    @staticmethod
    def to_entity(data: ColisCreate) -> Colis:
        return Colis(
            reference=data.reference,
            description=data.description,
            adresse_livraison=data.adresse_livraison,
            priorite=data.priorite.value,
            statut="CREE",
            client_expediteur_id=data.client_expediteur_id,
            destinataire_id=data.destinataire_id,
            livreur_id=data.livreur_id,
            zone_id=data.zone_id
        )

    @staticmethod
    def to_response(colis: Colis) -> ColisResponse:
        return ColisResponse.model_validate(colis)
