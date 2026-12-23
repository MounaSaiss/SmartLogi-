from app.modules.users.repository import UtilisateurRepository
from app.modules.users.service_impl import pwd_context
from app.core.security import create_access_token


class AuthService:

    def __init__(self, repository: UtilisateurRepository):
        self.repository = repository

    def login(self, email: str, mot_de_passe: str):

        utilisateur = self.repository.get_by_email(email)

        if not utilisateur:
            return None

        if not pwd_context.verify(
            mot_de_passe,
            utilisateur.mot_de_passe_hash
        ):
            return None

        access_token = create_access_token({
            "sub": str(utilisateur.id),
            "role": utilisateur.role
        })

        return access_token