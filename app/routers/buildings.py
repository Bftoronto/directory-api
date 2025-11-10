from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas
from app.dependencies import verify_api_key

router = APIRouter(prefix="/buildings", tags=["buildings"])

@router.get("", response_model=List[schemas.Building])
def get_buildings(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    """Получить список всех зданий"""
    buildings = db.query(models.Building).all()
    return buildings

@router.get("/{building_id}/organizations", response_model=List[schemas.Organization])
def get_organizations_by_building(
    building_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    """Получить список всех организаций в конкретном здании"""
    building = db.query(models.Building).filter(models.Building.id == building_id).first()
    if not building:
        raise HTTPException(status_code=404, detail="Building not found")
    return building.organizations

