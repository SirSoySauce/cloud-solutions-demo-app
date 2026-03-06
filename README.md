# Cloud Solutions Demo App

Tiny FastAPI app that returns a useless fact on `GET /`.

## Setup

```bash
poetry install
```

## Run

```bash
poetry run uvicorn cloud_solutions_demo_app.main:app --reload
```

Then visit:

```
http://127.0.0.1:8000/
```

Example response:

```json
{
  "text": "Crocodiles and alligators are surprisingly fast on land..."
}
```
