from app.modules.livreurs.service import LivreurService
from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.mapper import LivreurMapper
from app.core.exceptions import ResourceNotFoundException


class LivreurServiceImpl(LivreurService):

    def __init__(self, repository: LivreurRepository):
        self.repository = repository

    def get_all_livreurs(self):
        livreurs = self.repository.get_all()
        return [LivreurMapper.to_response(l) for l in livreurs]

    def get_livreur_by_id(self, livreur_id):
        livreur = self.repository.get_by_id(livreur_id)

        if not livreur:
            raise ResourceNotFoundException("Livreur introuvable", 404)

        return LivreurMapper.to_response(livreur)

    def create_livreur(self, data):
        livreur = LivreurMapper.to_entity(data)
        created_livreur = self.repository.create(livreur)
        return LivreurMapper.to_response(created_livreur)
