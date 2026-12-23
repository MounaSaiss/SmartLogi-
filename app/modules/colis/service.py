
from abc import ABC, abstractmethod

from app.modules.colis.schemas import StatutColis


class ColisService(ABC):

    @abstractmethod
    def get_all_colis(self):
        pass

    @abstractmethod
    def get_colis_by_id(self, colis_id):
        pass

    @abstractmethod
    def create_colis(self, data):
        pass
    
    @abstractmethod
    def update_statut(self, colis_id: int, nouveau_statut: StatutColis):
        pass
    
    @abstractmethod
    def assigner_livreur(self, colis_id: int, livreur_id: int):
        pass

    @abstractmethod
    async def ajouter_preuve_livraison(self, colis_id: int, file):
        pass
    
    @abstractmethod
    def update_colis(self, colis_id: int, data):
        pass