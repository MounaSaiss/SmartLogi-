
from passlib.context import CryptContext

from app.modules.users.service import UtilisateurService
from app.modules.users.repository import UtilisateurRepository
from app.modules.users.mapper import UtilisateurMapper
from app.modules.users.models import RoleUtilisateur
from app.core.exceptions import (
    ResourceNotFoundException,
    ResourceConflictException,
    BusinessRuleException
)


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


class UtilisateurServiceImpl(UtilisateurService):

    def __init__(self, repository: UtilisateurRepository):
        self.repository = repository

    def create_utilisateur(self, data):
        utilisateur_existant = self.repository.get_by_email(
            str(data.email)
        )

        if utilisateur_existant:
            raise ResourceConflictException(
                "Cet email est déjà utilisé",
                409
            )

        roles_autorises = [
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.LIVREUR,
            RoleUtilisateur.CLIENT
        ]

        if data.role not in roles_autorises:
            raise BusinessRuleException("Rôle invalide")

        if data.role == RoleUtilisateur.LIVREUR:
            if not data.livreur_id or data.client_expediteur_id:
                raise BusinessRuleException(
                    "Un compte livreur doit être lié à un livreur"
                )

        elif data.role == RoleUtilisateur.CLIENT:
            if not data.client_expediteur_id or data.livreur_id:
                raise BusinessRuleException(
                    "Un compte client doit être lié à un client expéditeur"
                )

        elif data.livreur_id or data.client_expediteur_id:
            raise BusinessRuleException(
                "Un gestionnaire ne doit pas être lié à un livreur ou client"
            )

        mot_de_passe_hash = pwd_context.hash(data.mot_de_passe)

        utilisateur = UtilisateurMapper.to_entity(
            data,
            mot_de_passe_hash
        )

        try:
            utilisateur = self.repository.create(utilisateur)
            self.repository.db.commit()
            self.repository.db.refresh(utilisateur)

            return UtilisateurMapper.to_response(utilisateur)

        except Exception:
            self.repository.db.rollback()
            raise

    def get_all_utilisateurs(self):
        utilisateurs = self.repository.get_all()

        return [
            UtilisateurMapper.to_response(u)
            for u in utilisateurs
        ]

    def get_utilisateur_by_id(self, utilisateur_id: int):
        utilisateur = self.repository.get_by_id(utilisateur_id)

        if not utilisateur:
            raise ResourceNotFoundException(
                "Utilisateur introuvable",
                404
            )

        return UtilisateurMapper.to_response(utilisateur)

    def delete_utilisateur(self, utilisateur_id: int):
        utilisateur = self.repository.get_by_id(utilisateur_id)

        if not utilisateur:
            raise ResourceNotFoundException(
                "Utilisateur introuvable",
                404
            )

        try:
            self.repository.delete(utilisateur)
            self.repository.db.commit()

        except Exception:
            self.repository.db.rollback()
            raise

    def authenticate(self, email: str, mot_de_passe: str):
        utilisateur = self.repository.get_by_email(email)

        if not utilisateur:
            return None

        if not pwd_context.verify(
            mot_de_passe,
            utilisateur.mot_de_passe_hash
        ):
            return None

        return utilisateur
