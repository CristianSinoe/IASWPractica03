# Backend

API en FastAPI para clasificar escudos de la Premier League.

## Qué hace ahora

- Carga el modelo desde `../entrenamiento/models`.
- Si el modelo no existe y arrancas con Docker, el script de inicio lo entrena una sola vez.
- Expone la API en `http://localhost:8001`.

## Ejecución local sin Docker

Desde la raíz del proyecto:

```bash
export PYTHONPATH="$PWD:$PWD/backend"
pip install -r backend/requirements.txt
python -m entrenamiento.training.train
uvicorn app.main:app --host 0.0.0.0 --port 8000
```
