# backend/init_db.py
"""
Script para crear las tablas de la base de datos.
Debe ejecutarse una sola vez (o cada vez que se modifiquen los modelos).
"""

from app.db.models import Base
from app.db.session import engine
import os

def init():
    # Solo crear tablas si no existen
    if not os.path.exists("psichat.db") or os.environ.get("DATABASE_URL", "").startswith("postgresql"):
        print("🛠️  Creando tablas en la base de datos...")
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas creadas exitosamente.")
    else:
        print("✅ Las tablas ya existen en la base de datos.")

if __name__ == "__main__":
    init()
