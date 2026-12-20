
from abc import ABC, abstractmethod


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
