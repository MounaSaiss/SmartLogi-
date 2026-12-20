from abc import ABC, abstractmethod


class HistoriqueStatutService(ABC):

    @abstractmethod
    def get_historique_by_colis_id(self, colis_id: int):
        pass