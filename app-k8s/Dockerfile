FROM docker.io/library/python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8080
# Directorio donde se montará el Persistent Volume
RUN mkdir -p /data
CMD ["python", "app.py"]
