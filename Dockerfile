FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    python3-tk \
    tk \
    && rm -rf /var/lib/apt/lists/*

COPY . .

RUN pip install --no-cache-dir customtkinter pillow

CMD ["python", "main.py"]