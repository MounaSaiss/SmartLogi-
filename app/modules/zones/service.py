from abc import ABC, abstractmethod


class ZoneService(ABC):

    @abstractmethod
    def get_all_zones(self):
        pass

    @abstractmethod
    def get_zone_by_id(self, zone_id):
        pass

    @abstractmethod
    def create_zone(self, zone):
        pass