from fastapi import APIRouter, Depends, status

from app.modules.users.service_impl import UtilisateurServiceImpl
from app.modules.users.dependencies import get_utilisateur_service
from app.modules.users.security import require_role
from app.modules.users.models import RoleUtilisateur

from app.modules.users.schemas import (
    UtilisateurCreate,
    UtilisateurResponse
)


router = APIRouter(
    prefix="/utilisateurs",
    tags=["Utilisateurs"]
)


@router.post(
    "/",
    response_model=UtilisateurResponse,
    status_code=status.HTTP_201_CREATED
)
def create_utilisateur(
    data: UtilisateurCreate,
    service: UtilisateurServiceImpl = Depends(get_utilisateur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.create_utilisateur(data)


@router.get(
    "/",
    response_model=list[UtilisateurResponse]
)
def get_all_utilisateurs(
    service: UtilisateurServiceImpl = Depends(get_utilisateur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_all_utilisateurs()


@router.get(
    "/{utilisateur_id}",
    response_model=UtilisateurResponse
)
def get_utilisateur_by_id(
    utilisateur_id: int,
    service: UtilisateurServiceImpl = Depends(get_utilisateur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_utilisateur_by_id(utilisateur_id)


@router.delete(
    "/{utilisateur_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_utilisateur(
    utilisateur_id: int,
    service: UtilisateurServiceImpl = Depends(get_utilisateur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    service.delete_utilisateur(utilisateur_id)