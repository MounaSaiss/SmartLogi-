from app.modules.livreurs.models import Livreur
from app.modules.livreurs.schemas import LivreurCreate, LivreurResponse


class LivreurMapper:

    @staticmethod
    def to_entity(data: LivreurCreate) -> Livreur:
        return Livreur(
            nom=data.nom,
            prenom=data.prenom,
            telephone=data.telephone,
            vehicule=data.vehicule,
            zone_id=data.zone_id
        )

    @staticmethod
    def to_response(livreur: Livreur) -> LivreurResponse:
        return LivreurResponse.model_validate(livreur)
