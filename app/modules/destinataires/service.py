
from abc import ABC, abstractmethod


class DestinataireService(ABC):

    @abstractmethod
    def get_all_destinataires(self):
        pass

    @abstractmethod
    def get_destinataire_by_id(self, destinataire_id):
        pass

    @abstractmethod
    def create_destinataire(self, data):
        pass
