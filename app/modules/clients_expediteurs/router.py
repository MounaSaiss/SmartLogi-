from fastapi import APIRouter, Depends, HTTPException, status

from app.modules.clients_expediteurs.schemas import (
    ClientExpediteurCreate,
    ClientExpediteurResponse
)
from app.modules.clients_expediteurs.service_impl import ClientExpediteurServiceImpl
from app.modules.clients_expediteurs.dependencies import get_client_expediteur_service

from app.modules.users.security import get_current_user, require_role
from app.modules.users.models import RoleUtilisateur


router = APIRouter(
    prefix="/clients-expediteurs",
    tags=["Clients Expéditeurs"]
)


@router.get("/", response_model=list[ClientExpediteurResponse])
def get_clients(
    service: ClientExpediteurServiceImpl = Depends(get_client_expediteur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_all_clients()


@router.get("/{client_id}", response_model=ClientExpediteurResponse)
def get_client(
    client_id: int,
    service: ClientExpediteurServiceImpl = Depends(get_client_expediteur_service),
    current_user=Depends(get_current_user)
):
    if current_user.role == RoleUtilisateur.CLIENT:
        if current_user.client_expediteur_id != client_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Accès interdit"
            )

    elif current_user.role != RoleUtilisateur.GESTIONNAIRE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès interdit"
        )

    return service.get_client_by_id(client_id)


@router.post("/", response_model=ClientExpediteurResponse, status_code=201)
def create_client(
    data: ClientExpediteurCreate,
    service: ClientExpediteurServiceImpl = Depends(get_client_expediteur_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.create_client(data)