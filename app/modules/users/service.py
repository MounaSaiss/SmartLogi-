
from abc import ABC, abstractmethod


class UtilisateurService(ABC):

    @abstractmethod
    def create_utilisateur(self, data):
        pass

    @abstractmethod
    def get_all_utilisateurs(self):
        pass

    @abstractmethod
    def get_utilisateur_by_id(self, utilisateur_id: int):
        pass

    @abstractmethod
    def delete_utilisateur(self, utilisateur_id: int):
        pass

    @abstractmethod
    def authenticate(self, email: str, mot_de_passe: str):
        pass
