# MoneyPrinterTurbo - Deployment Guide

## Overview

This guide covers various deployment options for MoneyPrinterTurbo, from local development setup to production deployment scenarios.

## Prerequisites

### System Requirements
- **Python**: 3.8 or higher
- **Memory**: Minimum 4GB RAM (8GB+ recommended)
- **Storage**: 10GB+ free space for video materials and generated content
- **CPU**: Multi-core processor recommended for video processing
- **GPU**: Optional, for faster Whisper transcription

### Required Software
- **Python 3.8+**: Core runtime environment
- **FFMPEG**: Video processing (auto-installed if not found)
- **ImageMagick**: Text rendering (manual installation required on Windows)
- **Git**: For cloning the repository

## Local Development Setup

### 1. Clone Repository
```bash
git clone https://github.com/harry0703/MoneyPrinterTurbo.git
cd MoneyPrinterTurbo
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Application
```bash
# Copy example configuration
cp config.example.toml config.toml

# Edit configuration with your API keys
# nano config.toml  # Linux/Mac
# notepad config.toml  # Windows
```

### 5. Install System Dependencies

#### Windows
```bash
# Download and install ImageMagick
# https://imagemagick.org/archive/binaries/ImageMagick-7.1.1-29-Q16-x64-static.exe

# Update config.toml with ImageMagick path
imagemagick_path = "C:\\Program Files (x86)\\ImageMagick-7.1.1-Q16\\magick.exe"
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install imagemagick ffmpeg
```

#### macOS
```bash
brew install imagemagick ffmpeg
```

### 6. Start Application
```bash
# API Server
python main.py

# Web UI (separate terminal)
streamlit run webui/Main.py
```

## Production Deployment

### Docker Deployment

#### Single Container
```dockerfile
# Use provided Dockerfile
docker build -t moneyprinter-turbo .
docker run -d \
  --name moneyprinter \
  -p 8080:8080 \
  -v $(pwd)/config.toml:/app/config.toml \
  -v $(pwd)/storage:/app/storage \
  moneyprinter-turbo
```

#### Docker Compose
```yaml
# docker-compose.yml
version: '3.8'

services:
  moneyprinter:
    build: .
    ports:
      - "8080:8080"
    volumes:
      - ./config.toml:/app/config.toml
      - ./storage:/app/storage
      - ./resource:/app/resource
    environment:
      - PYTHONUNBUFFERED=1
    restart: unless-stopped
    depends_on:
      - redis

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - moneyprinter
    restart: unless-stopped

volumes:
  redis_data:
```

#### Start with Docker Compose
```bash
docker-compose up -d
```

### Manual Production Setup

#### 1. System Preparation
```bash
# Create application user
sudo useradd -m -s /bin/bash moneyprinter
sudo su - moneyprinter

# Clone and setup application
git clone https://github.com/harry0703/MoneyPrinterTurbo.git
cd MoneyPrinterTurbo
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 2. Configuration
```bash
# Production configuration
cp config.example.toml config.toml

# Edit for production
nano config.toml
```

**Production Config Example:**
```toml
listen_host = "127.0.0.1"  # Bind to localhost (behind proxy)
listen_port = 8080
enable_redis = true
redis_host = "localhost"
max_concurrent_tasks = 10
endpoint = "https://yourdomain.com"
```

#### 3. Systemd Service
```ini
# /etc/systemd/system/moneyprinter.service
[Unit]
Description=MoneyPrinter Turbo API Server
After=network.target

[Service]
Type=simple
User=moneyprinter
WorkingDirectory=/home/moneyprinter/MoneyPrinterTurbo
Environment=PATH=/home/moneyprinter/MoneyPrinterTurbo/venv/bin
ExecStart=/home/moneyprinter/MoneyPrinterTurbo/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

#### 4. Enable and Start Service
```bash
sudo systemctl daemon-reload
sudo systemctl enable moneyprinter
sudo systemctl start moneyprinter
sudo systemctl status moneyprinter
```

### Nginx Reverse Proxy

#### Configuration
```nginx
# /etc/nginx/sites-available/moneyprinter
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;

    client_max_body_size 100M;
    proxy_read_timeout 300s;
    proxy_connect_timeout 75s;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /ws/ {
        proxy_pass http://127.0.0.1:8080;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }

    location /static/ {
        alias /home/moneyprinter/MoneyPrinterTurbo/storage/;
        expires 1d;
        add_header Cache-Control "public, immutable";
    }
}
```

#### Enable Site
```bash
sudo ln -s /etc/nginx/sites-available/moneyprinter /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## Cloud Deployment Options

### AWS Deployment

#### EC2 Instance Setup
```bash
# Launch EC2 instance (t3.medium or larger)
# Install dependencies
sudo yum update -y
sudo yum install -y python3 python3-pip git nginx redis

# Clone and setup application
git clone https://github.com/harry0703/MoneyPrinterTurbo.git
cd MoneyPrinterTurbo
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### ECS Deployment
```yaml
# task-definition.json
{
  "family": "moneyprinter-turbo",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "1024",
  "memory": "2048",
  "executionRoleArn": "arn:aws:iam::account:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "moneyprinter",
      "image": "your-account.dkr.ecr.region.amazonaws.com/moneyprinter-turbo:latest",
      "portMappings": [
        {
          "containerPort": 8080,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "REDIS_HOST",
          "value": "your-redis-cluster.cache.amazonaws.com"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/moneyprinter-turbo",
          "awslogs-region": "us-west-2",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

### Google Cloud Platform

#### Cloud Run Deployment
```yaml
# cloudbuild.yaml
steps:
  - name: 'gcr.io/cloud-builders/docker'
    args: ['build', '-t', 'gcr.io/$PROJECT_ID/moneyprinter-turbo', '.']
  - name: 'gcr.io/cloud-builders/docker'
    args: ['push', 'gcr.io/$PROJECT_ID/moneyprinter-turbo']
  - name: 'gcr.io/cloud-builders/gcloud'
    args:
      - 'run'
      - 'deploy'
      - 'moneyprinter-turbo'
      - '--image'
      - 'gcr.io/$PROJECT_ID/moneyprinter-turbo'
      - '--platform'
      - 'managed'
      - '--region'
      - 'us-central1'
      - '--allow-unauthenticated'
```

#### Deploy Command
```bash
gcloud builds submit --config cloudbuild.yaml
```

### Azure Deployment

#### Container Instances
```bash
az container create \
  --resource-group myResourceGroup \
  --name moneyprinter-turbo \
  --image your-registry.azurecr.io/moneyprinter-turbo:latest \
  --cpu 2 \
  --memory 4 \
  --ports 8080 \
  --environment-variables REDIS_HOST=your-redis.redis.cache.windows.net
```

## Monitoring and Maintenance

### Health Monitoring
```bash
# Health check endpoint
curl http://localhost:8080/ping

# System status
curl http://localhost:8080/status
```

### Log Management
```bash
# View application logs
sudo journalctl -u moneyprinter -f

# Log rotation configuration
sudo nano /etc/logrotate.d/moneyprinter
```

### Backup Strategy
```bash
# Backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backup/moneyprinter_$DATE"

mkdir -p $BACKUP_DIR
cp -r /home/moneyprinter/MoneyPrinterTurbo/config.toml $BACKUP_DIR/
cp -r /home/moneyprinter/MoneyPrinterTurbo/storage $BACKUP_DIR/
tar -czf $BACKUP_DIR.tar.gz $BACKUP_DIR
rm -rf $BACKUP_DIR
```

### Performance Optimization
```toml
# Production optimizations
max_concurrent_tasks = 20  # Adjust based on resources
enable_redis = true        # Use Redis for scaling
material_directory = "/fast-storage/cache"  # Use SSD storage
```

## Security Considerations

### API Security
- **Authentication**: Enable token-based authentication
- **Rate Limiting**: Configure appropriate rate limits
- **HTTPS**: Always use HTTPS in production
- **Firewall**: Restrict access to necessary ports only

### Data Security
- **API Keys**: Store securely, never in code
- **File Permissions**: Restrict access to storage directories
- **Regular Updates**: Keep dependencies updated
- **Backup Encryption**: Encrypt backup files

### Network Security
```bash
# Firewall configuration
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS
sudo ufw deny 8080/tcp   # Block direct API access
sudo ufw enable
```

This deployment guide provides comprehensive instructions for setting up MoneyPrinterTurbo in various environments, from local development to production cloud deployments.
