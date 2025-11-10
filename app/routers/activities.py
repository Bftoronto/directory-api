from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas
from app.dependencies import verify_api_key
from app.utils import get_all_children_activity_ids

router = APIRouter(prefix="/activities", tags=["activities"])

@router.get("/{activity_id}/organizations", response_model=List[schemas.Organization])
def get_organizations_by_activity(
    activity_id: int,
    include_children: bool = Query(False, description="Включить дочерние виды деятельности"),
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    """Получить список организаций по виду деятельности"""
    activity = db.query(models.Activity).filter(models.Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")
    
    if include_children:
        # Получаем все дочерние activity IDs (максимум 3 уровня)
        activity_ids = get_all_children_activity_ids(db, activity_id, max_depth=3)
        organizations = db.query(models.Organization).join(
            models.organization_activity
        ).filter(
            models.organization_activity.c.activity_id.in_(activity_ids)
        ).distinct().all()
    else:
        organizations = activity.organizations
    
    return organizations

