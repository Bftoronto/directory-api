# Инструкция по развертыванию

## Быстрый старт через Docker Compose

```bash
docker-compose up --build
```

Приложение автоматически:
1. Создаст БД
2. Применит миграции (через Base.metadata.create_all)
3. Заполнит тестовыми данными
4. Запустит API на http://localhost:8000

## Создание миграций Alembic (опционально)

Если нужно использовать Alembic миграции вместо автоматического создания таблиц:

```bash
# Инициализация (если еще не сделано)
alembic init alembic

# Создание первой миграции
alembic revision --autogenerate -m "Initial migration"

# Применение миграции
alembic upgrade head
```

## Заполнение тестовыми данными

```bash
python init_db.py
```

## Проверка работы

1. Откройте Swagger UI: http://localhost:8000/docs
2. Все запросы требуют заголовок `X-API-Key: test-api-key-12345`
3. Попробуйте endpoints:
   - GET /buildings
   - GET /buildings/1/organizations
   - GET /activities/1/organizations?include_children=true
   - GET /organizations/1
   - GET /organizations/search/name?name=Рога

## Структура проекта

```
test_assignment/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI приложение
│   ├── database.py          # Подключение к БД
│   ├── models.py            # SQLAlchemy модели
│   ├── schemas.py           # Pydantic схемы
│   ├── dependencies.py      # API key проверка
│   └── routers/
│       ├── __init__.py
│       ├── organizations.py # Endpoints для организаций
│       ├── buildings.py      # Endpoints для зданий
│       └── activities.py    # Endpoints для видов деятельности
├── alembic/                 # Миграции (опционально)
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── init_db.py              # Скрипт заполнения тестовыми данными
└── README.md
```

