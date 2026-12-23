from fastapi import APIRouter, Depends, HTTPException, status

from app.modules.livreurs.schemas import LivreurCreate, LivreurResponse
from app.modules.livreurs.service_impl import LivreurServiceImpl
from app.modules.livreurs.dependencies import get_livreur_service

from app.modules.users.security import get_current_user, require_role
from app.modules.users.models import RoleUtilisateur


router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


@router.get("/", response_model=list[LivreurResponse])
def get_livreurs(
    service: LivreurServiceImpl = Depends(get_livreur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_all_livreurs()


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(
    livreur_id: int,
    service: LivreurServiceImpl = Depends(get_livreur_service),
    current_user=Depends(get_current_user)
):
    if current_user.role == RoleUtilisateur.LIVREUR:
        if current_user.livreur_id != livreur_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Accès interdit"
            )

    elif current_user.role != RoleUtilisateur.GESTIONNAIRE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès interdit"
        )

    return service.get_livreur_by_id(livreur_id)


@router.post("/", response_model=LivreurResponse, status_code=201)
def create_livreur(
    data: LivreurCreate,
    service: LivreurServiceImpl = Depends(get_livreur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.create_livreur(data)