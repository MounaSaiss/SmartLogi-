
from app.modules.users.models import Utilisateur
from app.modules.users.schemas import (
    UtilisateurCreate,
    UtilisateurResponse
)


class UtilisateurMapper:

    @staticmethod
    def to_entity(data: UtilisateurCreate, mot_de_passe_hash: str) -> Utilisateur:
        return Utilisateur(
            email=str(data.email),
            mot_de_passe_hash=mot_de_passe_hash,
            role=data.role,
            livreur_id=data.livreur_id,
            client_expediteur_id=data.client_expediteur_id
        )

    @staticmethod
    def to_response(utilisateur: Utilisateur) -> UtilisateurResponse:
        return UtilisateurResponse.model_validate(utilisateur)
