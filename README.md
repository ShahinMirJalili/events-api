# Events API

REST-API zum Verwalten von Events — Masterschool "From Dev to Prod" Homework.
Flask, pytest, Docker und GitHub Actions CI, deployt auf Render.

## Endpoints

| Methode | Pfad | Beschreibung |
|---------|------|--------------|
| GET | `/` | Health-Check |
| GET | `/events` | Alle Events |
| POST | `/events` | Event anlegen (`title` + `date` Pflicht, `location` optional) |
| GET | `/events/<id>` | Einzelnes Event |
| PUT | `/events/<id>` | Event aktualisieren |
| DELETE | `/events/<id>` | Event loeschen |

## Lokal starten

```bash
pip install -r requirements.txt
python app.py
```

## Tests

```bash
pytest -v
```

Unit-Tests: `tests/test_storage_unit.py` · Integrationstests: `tests/test_api_integration.py`

## Docker

```bash
docker build -t events-api .
docker run -p 8000:8000 events-api
```

## CI/CD

Jeder Push auf `main` laeuft durch GitHub Actions (`.github/workflows/ci.yml`):
Tests → Docker-Build → Push zu Docker Hub (wenn Secrets `DOCKERHUB_USERNAME` und `DOCKERHUB_TOKEN` gesetzt sind).

## Deployment

Laeuft auf Render als Web Service (Docker-Runtime, nutzt die `PORT`-Umgebungsvariable).
