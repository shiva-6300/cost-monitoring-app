# Dockerfile — Flask Cost Monitoring App
# Uses a slim Python image to keep the container small

# ── Base image ──
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# ── Install dependencies first (leverages Docker layer cache) ──
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Copy the rest of the app code ──
COPY . .

# Expose Flask port
EXPOSE 5000

# ── Start Flask ──
CMD ["python", "app.py"]
