
from abc import ABC, abstractmethod


class ClientExpediteurService(ABC):

    @abstractmethod
    def get_all_clients(self):
        pass

    @abstractmethod
    def get_client_by_id(self, client_id):
        pass

    @abstractmethod
    def create_client(self, data):
        pass
