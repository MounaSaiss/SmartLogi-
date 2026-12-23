
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status

from app.modules.colis.service_impl import ColisServiceImpl
from app.modules.colis.dependencies import get_colis_service
from app.modules.colis.schemas import (
    ColisCreate,
    ColisResponse,
    ColisAffectation,
    StatutColis
)

from app.modules.users.security import get_current_user, require_role
from app.modules.users.models import RoleUtilisateur


router = APIRouter(prefix="/colis", tags=["Colis"])


# Consulter tous les colis : Gestionnaire uniquement
@router.get("/", response_model=list[ColisResponse])
def get_colis(
    service: ColisServiceImpl = Depends(get_colis_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_all_colis()


# Consulter un colis : Gestionnaire, propriétaire ou livreur affecté
@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis_by_id(
    colis_id: int,
    service: ColisServiceImpl = Depends(get_colis_service),
    current_user=Depends(get_current_user)
):
    colis = service.get_colis_by_id(colis_id)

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

    return colis


# Créer un colis : Gestionnaire ou Client
@router.post("/", response_model=ColisResponse, status_code=201)
def create_colis(
    data: ColisCreate,
    service: ColisServiceImpl = Depends(get_colis_service),
    current_user=Depends(get_current_user)
):
    if current_user.role == RoleUtilisateur.CLIENT:
        data = data.model_copy(
            update={"client_expediteur_id": current_user.client_expediteur_id}
        )
    elif current_user.role != RoleUtilisateur.GESTIONNAIRE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès interdit"
        )

    return service.create_colis(data)


# Modifier le statut : Gestionnaire ou livreur affecté
@router.patch("/{colis_id}/statut", response_model=ColisResponse)
def update_statut(
    colis_id: int,
    nouveau_statut: StatutColis,
    service: ColisServiceImpl = Depends(get_colis_service),
    current_user=Depends(get_current_user)
):
    colis = service.get_colis_by_id(colis_id)

    if current_user.role == RoleUtilisateur.LIVREUR:
        if current_user.livreur_id != colis.livreur_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Ce colis ne vous est pas affecté"
            )
    elif current_user.role != RoleUtilisateur.GESTIONNAIRE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès interdit"
        )

    return service.update_statut(colis_id, nouveau_statut)


# Affecter un livreur : Gestionnaire uniquement
@router.patch("/{colis_id}/affecter", response_model=ColisResponse)
def assigner_livreur(
    colis_id: int,
    data: ColisAffectation,
    service: ColisServiceImpl = Depends(get_colis_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.assigner_livreur(colis_id, data.livreur_id)


# Ajouter une preuve : Livreur affecté uniquement
@router.post("/{colis_id}/preuve", response_model=ColisResponse)
async def ajouter_preuve_livraison(
    colis_id: int,
    file: UploadFile = File(...),
    service: ColisServiceImpl = Depends(get_colis_service),
    current_user=Depends(require_role(RoleUtilisateur.LIVREUR))
):
    colis = service.get_colis_by_id(colis_id)

    if current_user.livreur_id != colis.livreur_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ce colis ne vous est pas affecté"
        )

    return await service.ajouter_preuve_livraison(colis_id, file)
