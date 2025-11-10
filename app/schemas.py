from pydantic import BaseModel
from typing import List, Optional

class PhoneBase(BaseModel):
    phone: str

class PhoneCreate(PhoneBase):
    pass

class Phone(PhoneBase):
    id: int
    
    class Config:
        from_attributes = True

class BuildingBase(BaseModel):
    address: str
    latitude: float
    longitude: float

class BuildingCreate(BuildingBase):
    pass

class Building(BuildingBase):
    id: int
    
    class Config:
        from_attributes = True

class ActivityBase(BaseModel):
    name: str
    parent_id: Optional[int] = None

class ActivityCreate(ActivityBase):
    pass

class Activity(ActivityBase):
    id: int
    
    class Config:
        from_attributes = True

# Обновляем после определения Activity для рекурсивных ссылок
Activity.model_rebuild()

class OrganizationBase(BaseModel):
    name: str
    building_id: int

class OrganizationCreate(OrganizationBase):
    activity_ids: List[int] = []
    phones: List[str] = []

class Organization(OrganizationBase):
    id: int
    building: Building
    activities: List[Activity] = []
    phones: List[Phone] = []
    
    class Config:
        from_attributes = True

