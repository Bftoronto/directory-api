from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas
from app.dependencies import verify_api_key
from app.utils import get_all_children_activity_ids
import math

router = APIRouter(prefix="/organizations", tags=["organizations"])

def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Вычисляет расстояние между двумя точками в километрах"""
    R = 6371  # Радиус Земли в км
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    return R * c

@router.get("/{organization_id}", response_model=schemas.Organization)
def get_organization(
    organization_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    """Получить информацию об организации по ID"""
    org = db.query(models.Organization).filter(models.Organization.id == organization_id).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org

@router.get("/search/name", response_model=List[schemas.Organization])
def search_organizations_by_name(
    name: str = Query(..., description="Название организации для поиска"),
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    """Поиск организаций по названию"""
    organizations = db.query(models.Organization).filter(
        models.Organization.name.ilike(f"%{name}%")
    ).all()
    return organizations

@router.get("/nearby/radius", response_model=List[schemas.Organization])
def get_organizations_in_radius(
    latitude: float = Query(..., description="Широта центральной точки"),
    longitude: float = Query(..., description="Долгота центральной точки"),
    radius_km: float = Query(..., description="Радиус поиска в километрах"),
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    """Получить организации в заданном радиусе от точки"""
    # Получаем все здания
    buildings = db.query(models.Building).all()
    result_orgs = []
    
    for building in buildings:
        distance = haversine_distance(latitude, longitude, building.latitude, building.longitude)
        if distance <= radius_km:
            result_orgs.extend(building.organizations)
    
    return result_orgs

@router.get("/nearby/rectangle", response_model=List[schemas.Organization])
def get_organizations_in_rectangle(
    lat1: float = Query(..., description="Широта первой точки"),
    lon1: float = Query(..., description="Долгота первой точки"),
    lat2: float = Query(..., description="Широта второй точки"),
    lon2: float = Query(..., description="Долгота второй точки"),
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    """Получить организации в прямоугольной области"""
    min_lat = min(lat1, lat2)
    max_lat = max(lat1, lat2)
    min_lon = min(lon1, lon2)
    max_lon = max(lon1, lon2)
    
    buildings = db.query(models.Building).filter(
        models.Building.latitude >= min_lat,
        models.Building.latitude <= max_lat,
        models.Building.longitude >= min_lon,
        models.Building.longitude <= max_lon
    ).all()
    
    result_orgs = []
    for building in buildings:
        result_orgs.extend(building.organizations)
    
    return result_orgs

