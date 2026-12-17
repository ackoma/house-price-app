FROM python:3.11-slim

WORKDIR /code

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app and training script
COPY train.py .
COPY app/ ./app/

# Train the model inside the container image
RUN python train.py

# Security hardening: create and switch to a non-root user
RUN useradd -m appuser && chown -R appuser:appuser /code
USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
