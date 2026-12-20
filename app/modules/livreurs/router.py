from fastapi import APIRouter, Depends

from app.modules.livreurs.schemas import LivreurCreate, LivreurResponse
from app.modules.livreurs.service_impl import LivreurServiceImpl
from app.modules.livreurs.dependencies import get_livreur_service


router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


@router.get("/", response_model=list[LivreurResponse])
def get_livreurs(service: LivreurServiceImpl = Depends(get_livreur_service)):
    return service.get_all_livreurs()


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(livreur_id: int, service: LivreurServiceImpl = Depends(get_livreur_service)):
    return service.get_livreur_by_id(livreur_id)


@router.post("/", response_model=LivreurResponse, status_code=201)
def create_livreur(data: LivreurCreate, service: LivreurServiceImpl = Depends(get_livreur_service)):
    return service.create_livreur(data)
