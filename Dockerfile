# ==================================================
# Asset Management System - Dockerfile
# ==================================================

# Base Image
FROM python:3.11-slim

# Environment Variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set Working Directory
WORKDIR /app

# Copy Requirements File
COPY requirements.txt .

# Install Dependencies
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy Entire Project
COPY . .

# Create Logs Directory (for logger.py)
RUN mkdir -p logs

# Expose FastAPI Port
EXPOSE 8000

# Start FastAPI Application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]