# Directory API - Тестовое задание

REST API приложение для справочника Организаций, Зданий и Деятельности.

## Технологии

- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL
- Docker

## Быстрый старт

### Через Docker Compose

```bash
docker-compose up --build
```

API будет доступен по адресу: http://localhost:8000

Документация:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Локальная установка

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Настройте переменные окружения:
```bash
export DATABASE_URL="postgresql://user:password@localhost:5432/directory_db"
export API_KEY="test-api-key-12345"
```

3. Создайте БД и примените миграции:
```bash
alembic upgrade head
```

4. Запустите приложение:
```bash
uvicorn app.main:app --reload
```

## API Key

Все запросы требуют заголовок `X-API-Key` со значением `test-api-key-12345` (по умолчанию).

## Endpoints

- `GET /buildings` - список всех зданий
- `GET /buildings/{building_id}/organizations` - организации в здании
- `GET /activities/{activity_id}/organizations?include_children=true` - организации по деятельности
- `GET /organizations/{id}` - информация об организации
- `GET /organizations/search/name?name=...` - поиск по названию
- `GET /organizations/nearby/radius?latitude=...&longitude=...&radius_km=...` - поиск в радиусе
- `GET /organizations/nearby/rectangle?lat1=...&lon1=...&lat2=...&lon2=...` - поиск в прямоугольнике

## Структура БД

- **buildings** - здания с адресом и координатами
- **activities** - виды деятельности (дерево, максимум 3 уровня)
- **organizations** - организации
- **organization_phones** - телефоны организаций
- **organization_activity** - связь многие-ко-многим между организациями и видами деятельности

