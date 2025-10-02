FROM python:3.12-slim AS base

# # Prevents Python from writing .pyc files & keeps stdout unbuffered
# ENV PYTHONDONTWRITEBYTECODE=1 \
#     PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY main.py .

# Run uvicorn server
CMD ["uvicorn", "main:app", "--host=0.0.0.0", "--port=8000", "--log-level=info", "--workers=1"]
