from fastapi import APIRouter, Depends

from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse
)
from app.modules.destinataires.service_impl import DestinataireServiceImpl
from app.modules.destinataires.dependencies import get_destinataire_service

from app.modules.users.security import require_role
from app.modules.users.models import RoleUtilisateur


router = APIRouter(
    prefix="/destinataires",
    tags=["Destinataires"]
)


@router.get("/", response_model=list[DestinataireResponse])
def get_destinataires(
    service: DestinataireServiceImpl = Depends(get_destinataire_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_all_destinataires()


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(
    destinataire_id: int,
    service: DestinataireServiceImpl = Depends(get_destinataire_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_destinataire_by_id(destinataire_id)


@router.post("/", response_model=DestinataireResponse, status_code=201)
def create_destinataire(
    data: DestinataireCreate,
    service: DestinataireServiceImpl = Depends(get_destinataire_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.create_destinataire(data)