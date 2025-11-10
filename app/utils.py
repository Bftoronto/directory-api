from sqlalchemy.orm import Session
from app import models

def get_all_children_activity_ids(db: Session, activity_id: int, max_depth: int = 3, current_depth: int = 0):
    """Рекурсивно получает все дочерние activity IDs с ограничением глубины"""
    if current_depth >= max_depth:
        return []
    
    activity = db.query(models.Activity).filter(models.Activity.id == activity_id).first()
    if not activity:
        return []
    
    result = [activity_id]
    children = db.query(models.Activity).filter(models.Activity.parent_id == activity_id).all()
    
    for child in children:
        result.extend(get_all_children_activity_ids(db, child.id, max_depth, current_depth + 1))
    
    return result

