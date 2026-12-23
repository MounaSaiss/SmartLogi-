
from fastapi import APIRouter, Depends, HTTPException, status

from app.modules.historique_statuts.schemas import HistoriqueStatutResponse
from app.modules.historique_statuts.service_impl import HistoriqueStatutServiceImpl
from app.modules.historique_statuts.dependencies import get_historique_statut_service

from app.modules.colis.service_impl import ColisServiceImpl
from app.modules.colis.dependencies import get_colis_service

from app.modules.users.security import get_current_user
from app.modules.users.models import RoleUtilisateur


router = APIRouter(
    prefix="/historique-statuts",
    tags=["Historique Statuts"]
)


@router.get("/colis/{colis_id}", response_model=list[HistoriqueStatutResponse])
def get_historique_by_colis_id(
    colis_id: int,
    service: HistoriqueStatutServiceImpl = Depends(get_historique_statut_service),
    colis_service: ColisServiceImpl = Depends(get_colis_service),
    current_user=Depends(get_current_user)
):
    colis = colis_service.get_colis_by_id(colis_id)

    if current_user.role == RoleUtilisateur.CLIENT:
        if current_user.client_expediteur_id != colis.client_expediteur_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Accès interdit"
            )

    elif current_user.role == RoleUtilisateur.LIVREUR:
        if current_user.livreur_id != colis.livreur_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Accès interdit"
            )

    elif current_user.role != RoleUtilisateur.GESTIONNAIRE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès interdit"
        )

    return service.get_historique_by_colis_id(colis_id)
