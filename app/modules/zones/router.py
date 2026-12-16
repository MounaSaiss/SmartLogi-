from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.zones.schemas import ZoneCreate, ZoneResponse
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.service_impl import ZoneServiceImpl

router = APIRouter(prefix="/zones", tags=["Zones"])


def get_zone_service(db: Session = Depends(get_db)):
    repository = ZoneRepository(db)
    return ZoneServiceImpl(repository)


@router.get("/", response_model=list[ZoneResponse]) #return une list de zones 
def get_zones(service: ZoneServiceImpl = Depends(get_zone_service)):
    return service.get_all_zones()


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(zone_id: int, service: ZoneServiceImpl = Depends(get_zone_service)):
    return service.get_zone_by_id(zone_id)


@router.post("/", response_model=ZoneResponse, status_code=201)
def create_zone(data: ZoneCreate, service: ZoneServiceImpl = Depends(get_zone_service)):
    return service.create_zone(data)   