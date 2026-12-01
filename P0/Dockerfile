FROM python:3.11-slim
WORKDIR /P0
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8080
WORKDIR /P0/src
CMD ["python", "app.py"]