# Using official NVIDIA JetPack 6 base image for Ubuntu 22.04
FROM nvcr.io/nvidia/l4t-base:r36.4.0

WORKDIR /app

# Install Python and essential system tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-pip \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy dependencies and install
COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy application files
COPY app/ ./app

EXPOSE 8000

# Environment variables to trigger NVIDIA container runtime capabilities
ENV NVIDIA_VISIBLE_DEVICES=all
ENV NVIDIA_DRIVER_CAPABILITIES=all

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]