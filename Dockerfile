FROM python:3-slim

WORKDIR /app

COPY nutrition/ ./nutrition/
COPY main.py .

CMD ["python", "main.py"]