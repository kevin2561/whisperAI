FROM python:3.12-slim

# Instalar dependencias del sistema y ffmpeg
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

# Crear carpeta de trabajo
WORKDIR /app

# Copiar dependencias de Python
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código
COPY . .

# Exponer puerto
EXPOSE 5000
#
RUN pip install gunicorn


# Arrancar la app con gunicorn (más estable que flask run)
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]
