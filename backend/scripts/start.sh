#!/bin/sh
set -e

python -m backend.scripts.ensure_model
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
