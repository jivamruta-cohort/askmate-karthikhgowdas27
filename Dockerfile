# AskMate in a container. Write the lines Madhu's step describes, one instruction per line.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --create-home askmate
USER askmate
CMD uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}