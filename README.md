# Cloud Solutions Demo App

Tiny FastAPI app that returns a useless fact on `GET /`.

## Setup

```bash
poetry install
```

## Run

```bash
poetry run uvicorn main:app --reload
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
