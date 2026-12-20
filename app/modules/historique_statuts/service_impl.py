from app.modules.historique_statuts.service import HistoriqueStatutService
from app.modules.historique_statuts.repository import HistoriqueStatutRepository
from app.modules.historique_statuts.mapper import HistoriqueStatutMapper


class HistoriqueStatutServiceImpl(HistoriqueStatutService):

    def __init__(self, repository: HistoriqueStatutRepository):
        self.repository = repository

    def get_historique_by_colis_id(self, colis_id: int):
        historiques = self.repository.get_by_colis_id(colis_id)

        return [
            HistoriqueStatutMapper.to_response(h)
            for h in historiques
        ]