#!/bin/bash
# backend/init.sh

# Inicializar base de datos
python init_db.py

# Iniciar la aplicación
exec python -m uvicorn app.main:app --host 0.0.0.0 --port 8000