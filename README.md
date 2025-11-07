# Incident Tracker

Сервис для учёта инцидентов (сообщения от операторов, мониторинга, партнёров).

## НАСТРОЙКА .env


1. Создайте файл `.env` в корневой директории проекта (рядом с `manage.py`).
2. Заполните его согласно шаблону:
   ```env
   SECRET_KEY=ваш-длинный-случайный-ключ
   DEBUG=True
   ALLOWED_HOSTS=127.0.0.1,localhost
   DATABASE_URL=db.sqlite3
## Запуск

1. Установите Python 3.x и pip.
2. Создайте виртуальное окружение:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   # или venv\Scripts\activate  # Windows
3. Установите зависимости:
    ```bash
    pip install -r requirements.txt
4. Примените миграции:
    ```bash
    python manage.py migrate
5. Запустите сервер:
    ```bash
    python manage.py runserver
Сервер будет доступен по адресу: http://127.0.0.1:8000

## ЭНДПОИНТЫ

1. **Создать инцидент**  
- Метод: POST  
- URL: `/api/incidents/`  
- Тело запроса (JSON):
  ```json
  {  
    "description": "Текст описания инцидента",
    "status": "no_internet",               // no_internet/no_answer/report_error
    "source": "operator"           // operator/monitoring/partner
  }
  ```
- Ответ (201 Created):
  ```json
  {
    "id": 1,
    "status": "no_internet",
    "created_at": "2025-11-07T10:00:00Z"
  }
  ```

2. **Получить список инцидентов**  
- Метод: GET  
- URL: `/api/incidents/list/`  
- Параметры запроса (опционально):  
  - `?status=new` — фильтр по статусу  
- Ответ (200 OK):
  ```json
  {
    "incidents": [
      {
        "id": 1,
        "description": "Текст описания",
        "status": "no_internet",
        "source": "operator",
        "created_at": "2025-11-7T10:00:00Z"
      }
    ]
  }
  ```

3. **Обновить статус инцидента**  
- Метод: PATCH  
- URL: `/api/incidents/{incident_id}/status/`  
  - `{incident_id}` — числовой ID инцидента  
- Тело запроса (JSON):
  ```json
  {
    "status": "no_answer"      // новый статус
  }
  ```
- Ответы:  
  - 200 OK:
    ```json
    {
      "id": 1,
      "status": "no_answer"
    }
    ```
  - 404 Not Found: `{"error": "Incident not found"}`  
  - 400 Bad Request: `{"error": "Missing status field"}`
