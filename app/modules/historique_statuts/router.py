from fastapi import APIRouter, Depends

from app.modules.historique_statuts.schemas import HistoriqueStatutResponse
from app.modules.historique_statuts.service_impl import HistoriqueStatutServiceImpl
from app.modules.historique_statuts.dependencies import get_historique_statut_service


router = APIRouter(
    prefix="/historique-statuts",
    tags=["Historique Statuts"]
)


@router.get("/colis/{colis_id}", response_model=list[HistoriqueStatutResponse])
def get_historique_by_colis_id(
    colis_id: int,
    service: HistoriqueStatutServiceImpl = Depends(get_historique_statut_service)
):
    return service.get_historique_by_colis_id(colis_id)