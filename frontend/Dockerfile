# frontend/Dockerfile
FROM node:18-alpine

WORKDIR /app

# Copiar package.json y package-lock.json
COPY package*.json ./

# Instalar todas las dependencias
RUN npm ci

# Instalar jspdf que falta en las dependencias
RUN npm install jspdf

# Copiar código fuente
COPY . .

# Construir la aplicación
RUN npm run build

# Instalar serve para servir la aplicación
RUN npm install -g serve

# Exponer puerto
EXPOSE 5173

# Comando por defecto
CMD ["serve", "-s", "dist", "-l", "5173"]