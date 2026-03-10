FROM python:3.11-slim

WORKDIR /app

# Copy project into image (build context is project root via docker-compose)
COPY . /app

RUN pip install --upgrade pip \
    && pip install -r requirements.txt

EXPOSE 8000

CMD ["uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
