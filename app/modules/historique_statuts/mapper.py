from app.modules.historique_statuts.models import HistoriqueStatut
from app.modules.historique_statuts.schemas import HistoriqueStatutResponse


class HistoriqueStatutMapper:

    @staticmethod
    def to_response(historique: HistoriqueStatut) -> HistoriqueStatutResponse:
        return HistoriqueStatutResponse.model_validate(historique)