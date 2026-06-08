# Clasificador de Escudos - Docker

## Estructura actual

```text
.
├── backend/         # API FastAPI y arranque del modelo
├── entrenamiento/   # dataset, scripts de entrenamiento y artefactos del modelo
├── frontend/        # aplicación React compilada y servida con Nginx
└── docker-compose.yml
```

## Cómo funciona ahora

- El backend comprueba si existen `entrenamiento/models/premier_league_cnn.keras` y `entrenamiento/models/class_indices.json`.
- Si no existen, entrena el modelo una sola vez usando `entrenamiento/dataset`.
- Cuando el modelo ya existe, los siguientes arranques reutilizan los artefactos y no vuelven a entrenar.
- El frontend queda publicado en `http://localhost:5173`.
- La API queda publicada en `http://localhost:8001`.

## Contenido versionado

- El repositorio incluye el código fuente y los artefactos del modelo ya entrenado dentro de `entrenamiento/models`.
- El dataset de entrenamiento `entrenamiento/dataset` no se versiona para mantener el repositorio ligero. Si quieres volver a entrenar desde cero, necesitas contar con ese dataset localmente.

## Levantar todo con Docker Compose

```bash
docker compose up --build
```

Abre:

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8001`
- Healthcheck: `http://localhost:8001/api/health`

## Reentrenar manualmente

Solo si quieres regenerar el modelo:

```bash
docker compose --profile tools run --rm entrenamiento
```

## Parar los contenedores

```bash
docker compose down
```
