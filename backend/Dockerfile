FROM python:3.12-slim

WORKDIR /app

# Install backend dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application files
COPY app ./app

# Create a non-root user
RUN useradd --create-home carcare
USER carcare

# Default backend port
EXPOSE 8000

# Start the FastAPI application
CMD ["sh", "-c", "exec python -m uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]