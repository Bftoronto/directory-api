from fastapi import FastAPI
from app.database import engine, Base
from app.routers import organizations, buildings, activities

# Создаем таблицы при старте (в продакшене лучше через миграции)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Directory API",
    description="REST API для справочника Организаций, Зданий и Деятельности",
    version="1.0.0"
)

app.include_router(organizations.router)
app.include_router(buildings.router)
app.include_router(activities.router)

@app.get("/")
def root():
    return {"message": "Directory API", "docs": "/docs"}

