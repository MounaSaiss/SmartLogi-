
from app.modules.colis.service import ColisService
from app.modules.colis.repository import ColisRepository
from app.modules.colis.mapper import ColisMapper
from app.modules.colis.schemas import StatutColis
from app.core.exceptions import (
    ResourceNotFoundException,
    BusinessRuleException
)
from app.modules.historique_statuts.models import HistoriqueStatut
from datetime import datetime


class ColisServiceImpl(ColisService):

    def __init__(
        self,
        repository: ColisRepository,
        historique_repository
    ):
        self.repository = repository
        self.historique_repository = historique_repository
        
        
    def get_all_colis(self):
        colis = self.repository.get_all()
        return [ColisMapper.to_response(c) for c in colis]

    def get_colis_by_id(self, colis_id):
        colis = self.repository.get_by_id(colis_id)

        if not colis:
            raise ResourceNotFoundException("Colis introuvable", 404)

        return ColisMapper.to_response(colis)


    def generate_reference(self):
        dernier_colis = self.repository.get_last_colis()

        if dernier_colis:
            numero = dernier_colis.id + 1
        else:
            numero = 1

        annee = datetime.now().year
        return f"SL-{annee}-{numero:06d}"


    def create_colis(self, data):
        colis = ColisMapper.to_entity(data)
        colis.reference = self.generate_reference()
        created_colis = self.repository.create(colis)
        return ColisMapper.to_response(created_colis)


    def update_statut(self, colis_id: int, nouveau_statut: StatutColis):

        colis = self.repository.get_by_id(colis_id)

        if not colis:
            raise ResourceNotFoundException("Colis introuvable", 404)

        transitions = {
            StatutColis.CREE: StatutColis.COLLECTE,
            StatutColis.COLLECTE: StatutColis.EN_STOCK,
            StatutColis.EN_STOCK: StatutColis.EN_TRANSIT,
            StatutColis.EN_TRANSIT: StatutColis.LIVRE
        }

        statut_actuel = StatutColis(colis.statut)

        if transitions.get(statut_actuel) != nouveau_statut:
            raise BusinessRuleException("Transition de statut non autorisée")

        ancien_statut = colis.statut
        updated_colis = self.repository.update(colis, nouveau_statut.value)
        
        historique = HistoriqueStatut(
            colis_id=colis.id,
            ancien_statut=ancien_statut,
            nouveau_statut=nouveau_statut.value
        )

        self.historique_repository.add(historique)
        self.repository.db.commit()
        self.repository.db.refresh(updated_colis)
        return ColisMapper.to_response(updated_colis)