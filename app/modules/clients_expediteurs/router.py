
from fastapi import APIRouter, Depends

from app.modules.clients_expediteurs.schemas import (
    ClientExpediteurCreate,
    ClientExpediteurResponse
)
from app.modules.clients_expediteurs.service_impl import ClientExpediteurServiceImpl
from app.modules.clients_expediteurs.dependencies import get_client_expediteur_service


router = APIRouter(
    prefix="/clients-expediteurs",
    tags=["Clients Expéditeurs"]
)


@router.get("/", response_model=list[ClientExpediteurResponse])
def get_clients(service: ClientExpediteurServiceImpl = Depends(get_client_expediteur_service)):
    return service.get_all_clients()


@router.get("/{client_id}", response_model=ClientExpediteurResponse)
def get_client(client_id: int, service: ClientExpediteurServiceImpl = Depends(get_client_expediteur_service)):
    return service.get_client_by_id(client_id)


@router.post("/", response_model=ClientExpediteurResponse, status_code=201)
def create_client(data: ClientExpediteurCreate, service: ClientExpediteurServiceImpl = Depends(get_client_expediteur_service)):
    return service.create_client(data)
