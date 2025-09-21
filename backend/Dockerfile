# backend/Dockerfile
FROM python:3.9-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar archivos de requerimientos
COPY requirements.txt .

# Filtrar requirements.txt para excluir python-magic-bin (solo para Windows)
RUN grep -v "python-magic-bin" requirements.txt > requirements_filtered.txt

# Instalar dependencias de Python
RUN pip install --no-cache-dir -r requirements_filtered.txt

# Copiar código fuente
COPY . .

# Crear directorios necesarios
RUN mkdir -p logs ml_models/emotion_detection ml_models/style_classification uploads temp

# Hacer ejecutable el script de inicialización
RUN chmod +x init.sh

# Exponer puerto
EXPOSE 8000

# Comando por defecto
CMD ["./init.sh"]