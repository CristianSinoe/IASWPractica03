# Frontend

Aplicación React + Vite para subir una imagen y consultar la predicción del backend.

## Ejecución local sin Docker

Desde `frontend/`:

```bash
npm install
npm run dev
```

Por defecto espera el backend en `http://localhost:8001`.

## Ejecución con Docker

El frontend compilado se publica con Nginx en `http://localhost:5173`.
