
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
