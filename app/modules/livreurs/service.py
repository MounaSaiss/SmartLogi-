from abc import ABC, abstractmethod


class LivreurService(ABC):

    @abstractmethod
    def get_all_livreurs(self):
        pass

    @abstractmethod
    def get_livreur_by_id(self, livreur_id):
        pass

    @abstractmethod
    def create_livreur(self, data):
        pass
