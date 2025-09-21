#!/usr/bin/env python3
"""
Script de prueba para verificar el comportamiento del script de inicialización
en diferentes condiciones.
"""

import os
import sys
from unittest.mock import patch

# Agregar el directorio backend al path para importar los módulos
sys.path.insert(0, '/app')

def test_init_db():
    """Prueba el comportamiento del script de inicialización en diferentes condiciones."""
    
    # Importar el módulo después de modificar el path
    from init_db import init
    
    print("=== Prueba 1: DATABASE_URL con PostgreSQL ===")
    with patch.dict(os.environ, {'DATABASE_URL': 'postgresql://user:pass@localhost/db'}):
        print(f"DATABASE_URL: {os.environ.get('DATABASE_URL', '')}")
        print(f"DATABASE_URL empieza con postgresql: {os.environ.get('DATABASE_URL', '').startswith('postgresql')}")
        print("Archivo psichat.db existe:", os.path.exists("psichat.db"))
        print("Resultado esperado: Debe crear tablas (porque es PostgreSQL)")
        init()
        print()
    
    print("=== Prueba 2: DATABASE_URL con SQLite ===")
    with patch.dict(os.environ, {'DATABASE_URL': 'sqlite:///./test.db'}):
        print(f"DATABASE_URL: {os.environ.get('DATABASE_URL', '')}")
        print(f"DATABASE_URL empieza con postgresql: {os.environ.get('DATABASE_URL', '').startswith('postgresql')}")
        print("Archivo psichat.db existe:", os.path.exists("psichat.db"))
        print("Resultado esperado: Debe crear tablas (porque es SQLite)")
        init()
        print()
    
    print("=== Prueba 3: Sin DATABASE_URL y sin archivo psichat.db ===")
    # Crear un archivo temporal para simular que no existe psichat.db
    temp_db = "temp_test.db"
    if os.path.exists(temp_db):
        os.remove(temp_db)
    
    with patch.dict(os.environ, {}, clear=True):
        print(f"DATABASE_URL: {os.environ.get('DATABASE_URL', '')}")
        print(f"DATABASE_URL empieza con postgresql: {os.environ.get('DATABASE_URL', '').startswith('postgresql')}")
        print("Archivo temp_test.db existe:", os.path.exists(temp_db))
        print("Resultado esperado: Debe crear tablas (porque no existe el archivo)")
        # Temporalmente cambiar el nombre del archivo en la función init
        from app.db.models import Base
        from app.db.session import engine
        def mock_init():
            if not os.path.exists(temp_db):
                print("🛠️  Creando tablas en la base de datos...")
                Base.metadata.create_all(bind=engine)
                print("✅ Tablas creadas exitosamente.")
            else:
                print("✅ Las tablas ya existen en la base de datos.")
        
        mock_init()
        print()

if __name__ == "__main__":
    test_init_db()