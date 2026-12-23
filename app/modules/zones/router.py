
from fastapi import APIRouter, Depends

from app.modules.zones.schemas import ZoneCreate, ZoneResponse
from app.modules.zones.service_impl import ZoneServiceImpl
from app.modules.zones.dependencies import get_zone_service

from app.modules.users.security import require_role
from app.modules.users.models import RoleUtilisateur


router = APIRouter(prefix="/zones", tags=["Zones"])


@router.get("/", response_model=list[ZoneResponse])
def get_zones(
    service: ZoneServiceImpl = Depends(get_zone_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_all_zones()


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(
    zone_id: int,
    service: ZoneServiceImpl = Depends(get_zone_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.get_zone_by_id(zone_id)


@router.post("/", response_model=ZoneResponse, status_code=201)
def create_zone(
    data: ZoneCreate,
    service: ZoneServiceImpl = Depends(get_zone_service),
    current_user=Depends(require_role(RoleUtilisateur.GESTIONNAIRE))
):
    return service.create_zone(data)
