FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip install uv

# Copy project files
COPY . .

RUN uv sync

# Expose port
EXPOSE 8000

# Set environment for production
ENV HOST=0.0.0.0
ENV PORT=8000

# Run the server directly with Python
CMD ["uv", "run", "microsoft-mcp"]
