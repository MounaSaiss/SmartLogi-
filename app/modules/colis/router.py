
from fastapi import APIRouter, Depends , UploadFile, File
from app.modules.colis.service_impl import ColisServiceImpl
from app.modules.colis.dependencies import get_colis_service
from app.modules.colis.schemas import (
    ColisCreate,
    ColisResponse,
    ColisAffectation,
    StatutColis
)

router = APIRouter(prefix="/colis", tags=["Colis"])


@router.get("/", response_model=list[ColisResponse])
def get_colis(service: ColisServiceImpl = Depends(get_colis_service)):
    return service.get_all_colis()


@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis_by_id(colis_id: int, service: ColisServiceImpl = Depends(get_colis_service)):
    return service.get_colis_by_id(colis_id)


@router.post("/", response_model=ColisResponse, status_code=201)
def create_colis(data: ColisCreate, service: ColisServiceImpl = Depends(get_colis_service)):
    return service.create_colis(data)


@router.patch("/{colis_id}/statut", response_model=ColisResponse)
def update_statut(
    colis_id: int,
    nouveau_statut: StatutColis,
    service: ColisServiceImpl = Depends(get_colis_service)
):
    return service.update_statut(colis_id, nouveau_statut)


@router.patch("/{colis_id}/affecter", response_model=ColisResponse)
def assigner_livreur(
    colis_id: int,
    data: ColisAffectation,
    service: ColisServiceImpl = Depends(get_colis_service)
):
    return service.assigner_livreur(colis_id, data.livreur_id)

@router.post("/{colis_id}/preuve", response_model=ColisResponse)
async def ajouter_preuve_livraison(
    colis_id: int,
    file: UploadFile = File(...),
    service: ColisServiceImpl = Depends(get_colis_service)
):
    return await service.ajouter_preuve_livraison(colis_id, file)