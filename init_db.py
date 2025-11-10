"""
Скрипт для заполнения БД тестовыми данными
"""
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import Base, Building, Activity, Organization, OrganizationPhone

# Создаем таблицы
Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    # Создаем здания
    building1 = Building(address="г. Москва, ул. Блюхера, 32/1", latitude=55.7558, longitude=37.6173)
    building2 = Building(address="г. Москва, ул. Ленина, 1, офис 3", latitude=55.7520, longitude=37.6156)
    building3 = Building(address="г. Москва, ул. Тверская, 10", latitude=55.7558, longitude=37.6175)
    
    db.add(building1)
    db.add(building2)
    db.add(building3)
    db.commit()
    
    # Создаем виды деятельности (дерево)
    # Уровень 1
    food = Activity(name="Еда", parent_id=None)
    cars = Activity(name="Автомобили", parent_id=None)
    
    db.add(food)
    db.add(cars)
    db.commit()
    
    # Уровень 2
    meat = Activity(name="Мясная продукция", parent_id=food.id)
    dairy = Activity(name="Молочная продукция", parent_id=food.id)
    cargo = Activity(name="Грузовые", parent_id=cars.id)
    passenger = Activity(name="Легковые", parent_id=cars.id)
    
    db.add(meat)
    db.add(dairy)
    db.add(cargo)
    db.add(passenger)
    db.commit()
    
    # Уровень 3
    parts = Activity(name="Запчасти", parent_id=passenger.id)
    accessories = Activity(name="Аксессуары", parent_id=passenger.id)
    
    db.add(parts)
    db.add(accessories)
    db.commit()
    
    # Создаем организации
    org1 = Organization(name='ООО "Рога и Копыта"', building_id=building1.id)
    org1.activities = [meat, dairy]
    
    org2 = Organization(name='ИП "Молочные реки"', building_id=building2.id)
    org2.activities = [dairy]
    
    org3 = Organization(name='ООО "АвтоПарт"', building_id=building3.id)
    org3.activities = [parts, accessories]
    
    org4 = Organization(name='ООО "Мясной двор"', building_id=building1.id)
    org4.activities = [meat]
    
    db.add(org1)
    db.add(org2)
    db.add(org3)
    db.add(org4)
    db.commit()
    
    # Добавляем телефоны
    phones_org1 = [
        OrganizationPhone(organization_id=org1.id, phone="2-222-222"),
        OrganizationPhone(organization_id=org1.id, phone="3-333-333"),
        OrganizationPhone(organization_id=org1.id, phone="8-923-666-13-13")
    ]
    
    phones_org2 = [
        OrganizationPhone(organization_id=org2.id, phone="8-999-123-45-67")
    ]
    
    phones_org3 = [
        OrganizationPhone(organization_id=org3.id, phone="8-800-555-35-35")
    ]
    
    phones_org4 = [
        OrganizationPhone(organization_id=org4.id, phone="8-495-111-22-33")
    ]
    
    for phone in phones_org1 + phones_org2 + phones_org3 + phones_org4:
        db.add(phone)
    
    db.commit()
    
    print("Тестовые данные успешно добавлены!")
    
except Exception as e:
    print(f"Ошибка: {e}")
    db.rollback()
finally:
    db.close()

