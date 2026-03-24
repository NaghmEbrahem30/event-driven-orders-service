# Event-Driven Orders Service

Production-style order processing API that demonstrates event-driven architecture patterns.

## Highlights

- FastAPI service with clear domain boundaries
- Event publishing and async worker processing
- Idempotent order handling with status transitions
- Automated tests with pytest
- Dockerized local run
- CI pipeline with GitHub Actions

## Endpoints

- `POST /orders` - create order and emit `order.created`
- `GET /orders/{order_id}` - fetch order status
- `GET /events` - inspect emitted events (demo visibility)

## Local Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Docker

```bash
docker compose up --build
```

## Tests

```bash
pytest -q
```
