# AutoCommit Deployment Guide

*Complete guide for deploying AutoCommit in production environments*

**Developed by Alqudimi Technology - All rights reserved**

## Table of Contents

1. [Deployment Overview](#deployment-overview)
2. [Prerequisites](#prerequisites)
3. [Environment Setup](#environment-setup)
4. [Docker Deployment](#docker-deployment)
5. [Manual Deployment](#manual-deployment)
6. [Cloud Deployment](#cloud-deployment)
7. [Database Configuration](#database-configuration)
8. [Security Configuration](#security-configuration)
9. [Monitoring and Logging](#monitoring-and-logging)
10. [Backup and Recovery](#backup-and-recovery)
11. [Performance Optimization](#performance-optimization)
12. [Troubleshooting](#troubleshooting)

## Deployment Overview

AutoCommit can be deployed in various environments, from single-server setups to distributed cloud architectures. This guide covers the most common deployment scenarios and best practices for production environments.

### Architecture Components

- **Frontend**: React application served by Nginx
- **Backend**: Flask API server with Gunicorn
- **Database**: PostgreSQL (recommended) or SQLite
- **Cache**: Redis (optional, for improved performance)
- **Reverse Proxy**: Nginx for load balancing and SSL termination
- **Process Manager**: Systemd or Docker for service management

### Deployment Options

1. **Docker Compose**: Recommended for development and small production deployments
2. **Kubernetes**: Ideal for large-scale, cloud-native deployments
3. **Manual Installation**: Traditional server deployment with direct installation
4. **Cloud Platforms**: AWS, Google Cloud, Azure, DigitalOcean

## Prerequisites

### System Requirements

#### Minimum Requirements
- **CPU**: 2 cores
- **RAM**: 4GB
- **Storage**: 20GB SSD
- **OS**: Ubuntu 20.04+ / CentOS 8+ / Debian 11+

#### Recommended Requirements
- **CPU**: 4+ cores
- **RAM**: 8GB+
- **Storage**: 50GB+ SSD
- **OS**: Ubuntu 22.04 LTS

### Software Dependencies

- **Docker**: 20.10+ (for Docker deployment)
- **Docker Compose**: 2.0+ (for Docker deployment)
- **Python**: 3.8+ (for manual deployment)
- **Node.js**: 16+ (for manual deployment)
- **PostgreSQL**: 13+ (recommended database)
- **Nginx**: 1.18+ (reverse proxy)
- **Git**: 2.25+ (version control)

### External Services

- **GitHub**: Personal access token with appropriate permissions
- **OpenAI**: API key for commit message generation
- **Slack**: Webhook URL for notifications (optional)
- **Email**: SMTP server for email notifications (optional)

## Environment Setup

### Environment Variables

Create a comprehensive `.env` file for production:

```bash
# Application Configuration
FLASK_ENV=production
SECRET_KEY=your-super-secret-key-here-change-this
DEBUG=False

# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/autocommit
SQLALCHEMY_DATABASE_URI=postgresql://username:password@localhost:5432/autocommit

# Redis Configuration (Optional)
REDIS_URL=redis://localhost:6379/0

# GitHub Integration
GITHUB_TOKEN=your-github-personal-access-token
GITHUB_WEBHOOK_SECRET=your-webhook-secret

# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key
OPENAI_MODEL=gpt-3.5-turbo

# Slack Integration (Optional)
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/your/webhook/url
SLACK_CHANNEL=#autocommit

# Email Configuration (Optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_USE_TLS=True

# Security Configuration
JWT_SECRET_KEY=your-jwt-secret-key
JWT_ACCESS_TOKEN_EXPIRES=3600
CORS_ORIGINS=https://your-domain.com

# Logging Configuration
LOG_LEVEL=INFO
LOG_FILE=/var/log/autocommit/app.log

# Performance Configuration
WORKERS=4
WORKER_CONNECTIONS=1000
MAX_REQUESTS=1000
MAX_REQUESTS_JITTER=100

# Monitoring (Optional)
SENTRY_DSN=your-sentry-dsn
PROMETHEUS_METRICS=True
```

### Security Considerations

1. **Generate Strong Secrets**: Use cryptographically secure random strings
2. **Restrict Database Access**: Use dedicated database user with minimal permissions
3. **Enable SSL/TLS**: Use HTTPS for all communications
4. **Firewall Configuration**: Restrict access to necessary ports only
5. **Regular Updates**: Keep all dependencies and system packages updated

## Docker Deployment

### Docker Compose Setup

Create a `docker-compose.prod.yml` file:

```yaml
version: '3.8'

services:
  # PostgreSQL Database
  postgres:
    image: postgres:15-alpine
    container_name: autocommit-postgres
    environment:
      POSTGRES_DB: autocommit
      POSTGRES_USER: autocommit
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "5432:5432"
    restart: unless-stopped
    networks:
      - autocommit-network

  # Redis Cache (Optional)
  redis:
    image: redis:7-alpine
    container_name: autocommit-redis
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"
    restart: unless-stopped
    networks:
      - autocommit-network

  # Backend API
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile.prod
    container_name: autocommit-backend
    environment:
      - DATABASE_URL=postgresql://autocommit:${POSTGRES_PASSWORD}@postgres:5432/autocommit
      - REDIS_URL=redis://redis:6379/0
    env_file:
      - .env
    volumes:
      - ./logs:/var/log/autocommit
      - ./uploads:/app/uploads
    ports:
      - "5000:5000"
    depends_on:
      - postgres
      - redis
    restart: unless-stopped
    networks:
      - autocommit-network

  # Frontend
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.prod
    container_name: autocommit-frontend
    ports:
      - "3000:80"
    restart: unless-stopped
    networks:
      - autocommit-network

  # Nginx Reverse Proxy
  nginx:
    image: nginx:alpine
    container_name: autocommit-nginx
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf
      - ./nginx/ssl:/etc/nginx/ssl
      - ./logs/nginx:/var/log/nginx
    ports:
      - "80:80"
      - "443:443"
    depends_on:
      - backend
      - frontend
    restart: unless-stopped
    networks:
      - autocommit-network

volumes:
  postgres_data:
  redis_data:

networks:
  autocommit-network:
    driver: bridge
```

### Backend Dockerfile

Create `backend/Dockerfile.prod`:

```dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd --create-home --shell /bin/bash autocommit
RUN chown -R autocommit:autocommit /app
USER autocommit

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/health || exit 1

# Start application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--timeout", "120", "app:app"]
```

### Frontend Dockerfile

Create `frontend/Dockerfile.prod`:

```dockerfile
# Build stage
FROM node:18-alpine AS builder

WORKDIR /app

# Copy package files
COPY package*.json ./
RUN npm ci --only=production

# Copy source code and build
COPY . .
RUN npm run build

# Production stage
FROM nginx:alpine

# Copy built files
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expose port
EXPOSE 80

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost/ || exit 1

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
```

### Nginx Configuration

Create `nginx/nginx.conf`:

```nginx
events {
    worker_connections 1024;
}

http {
    upstream backend {
        server backend:5000;
    }

    upstream frontend {
        server frontend:80;
    }

    # Rate limiting
    limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
    limit_req_zone $binary_remote_addr zone=login:10m rate=1r/s;

    server {
        listen 80;
        server_name your-domain.com;
        return 301 https://$server_name$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name your-domain.com;

        # SSL Configuration
        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512;
        ssl_prefer_server_ciphers off;

        # Security headers
        add_header X-Frame-Options DENY;
        add_header X-Content-Type-Options nosniff;
        add_header X-XSS-Protection "1; mode=block";
        add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload";

        # API routes
        location /api/ {
            limit_req zone=api burst=20 nodelay;
            proxy_pass http://backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Authentication routes (stricter rate limiting)
        location /api/auth/ {
            limit_req zone=login burst=5 nodelay;
            proxy_pass http://backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Frontend routes
        location / {
            proxy_pass http://frontend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            # Handle client-side routing
            try_files $uri $uri/ /index.html;
        }

        # Static files caching
        location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
            expires 1y;
            add_header Cache-Control "public, immutable";
        }
    }
}
```

### Deployment Commands

```bash
# Clone repository
git clone https://github.com/alqudimi-tech/autocommit.git
cd autocommit

# Set up environment
cp .env.example .env
# Edit .env with production values

# Build and start services
docker-compose -f docker-compose.prod.yml up -d

# Check service status
docker-compose -f docker-compose.prod.yml ps

# View logs
docker-compose -f docker-compose.prod.yml logs -f

# Initialize database
docker-compose -f docker-compose.prod.yml exec backend python -c "from app import create_app; from models import init_db; app = create_app(); init_db(app)"
```

## Manual Deployment

### System Preparation

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3 python3-pip python3-venv nodejs npm postgresql postgresql-contrib nginx git curl

# Create application user
sudo useradd --system --shell /bin/bash --home /opt/autocommit autocommit
sudo mkdir -p /opt/autocommit
sudo chown autocommit:autocommit /opt/autocommit
```

### Database Setup

```bash
# Switch to postgres user
sudo -u postgres psql

-- Create database and user
CREATE DATABASE autocommit;
CREATE USER autocommit WITH PASSWORD 'your-secure-password';
GRANT ALL PRIVILEGES ON DATABASE autocommit TO autocommit;
\q

# Configure PostgreSQL
sudo nano /etc/postgresql/13/main/postgresql.conf
# Uncomment and modify: listen_addresses = 'localhost'

sudo nano /etc/postgresql/13/main/pg_hba.conf
# Add: local   autocommit   autocommit   md5

sudo systemctl restart postgresql
```

### Backend Deployment

```bash
# Switch to application user
sudo -u autocommit -i

# Clone repository
cd /opt/autocommit
git clone https://github.com/alqudimi-tech/autocommit.git .

# Set up Python environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Configure environment
cp .env.example .env
nano .env  # Edit with production values

# Initialize database
python -c "from app import create_app; from models import init_db; app = create_app(); init_db(app)"

# Test application
python app.py  # Should start without errors
```

### Frontend Deployment

```bash
# Build frontend
cd /opt/autocommit/frontend
npm install
npm run build

# Copy built files to web directory
sudo mkdir -p /var/www/autocommit
sudo cp -r dist/* /var/www/autocommit/
sudo chown -R www-data:www-data /var/www/autocommit
```

### Service Configuration

Create systemd service file `/etc/systemd/system/autocommit.service`:

```ini
[Unit]
Description=AutoCommit API Server
After=network.target postgresql.service

[Service]
Type=exec
User=autocommit
Group=autocommit
WorkingDirectory=/opt/autocommit/backend
Environment=PATH=/opt/autocommit/venv/bin
ExecStart=/opt/autocommit/venv/bin/gunicorn --bind 127.0.0.1:5000 --workers 4 app:app
ExecReload=/bin/kill -s HUP $MAINPID
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start the service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable autocommit
sudo systemctl start autocommit
sudo systemctl status autocommit
```

### Nginx Configuration

Create `/etc/nginx/sites-available/autocommit`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    # SSL Configuration
    ssl_certificate /etc/ssl/certs/autocommit.crt;
    ssl_certificate_key /etc/ssl/private/autocommit.key;

    # Frontend
    location / {
        root /var/www/autocommit;
        try_files $uri $uri/ /index.html;
    }

    # API
    location /api/ {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable the site:

```bash
sudo ln -s /etc/nginx/sites-available/autocommit /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## Cloud Deployment

### AWS Deployment

#### Using AWS ECS with Fargate

1. **Create ECR repositories**:
```bash
aws ecr create-repository --repository-name autocommit-backend
aws ecr create-repository --repository-name autocommit-frontend
```

2. **Build and push Docker images**:
```bash
# Get login token
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789012.dkr.ecr.us-east-1.amazonaws.com

# Build and push backend
docker build -t autocommit-backend backend/
docker tag autocommit-backend:latest 123456789012.dkr.ecr.us-east-1.amazonaws.com/autocommit-backend:latest
docker push 123456789012.dkr.ecr.us-east-1.amazonaws.com/autocommit-backend:latest

# Build and push frontend
docker build -t autocommit-frontend frontend/
docker tag autocommit-frontend:latest 123456789012.dkr.ecr.us-east-1.amazonaws.com/autocommit-frontend:latest
docker push 123456789012.dkr.ecr.us-east-1.amazonaws.com/autocommit-frontend:latest
```

3. **Create ECS task definition**:
```json
{
  "family": "autocommit",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "1024",
  "memory": "2048",
  "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "123456789012.dkr.ecr.us-east-1.amazonaws.com/autocommit-backend:latest",
      "portMappings": [
        {
          "containerPort": 5000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "DATABASE_URL",
          "value": "postgresql://username:password@rds-endpoint:5432/autocommit"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/autocommit",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

### Google Cloud Platform

#### Using Google Cloud Run

```bash
# Build and deploy backend
gcloud builds submit --tag gcr.io/PROJECT-ID/autocommit-backend backend/
gcloud run deploy autocommit-backend \
  --image gcr.io/PROJECT-ID/autocommit-backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated

# Build and deploy frontend
gcloud builds submit --tag gcr.io/PROJECT-ID/autocommit-frontend frontend/
gcloud run deploy autocommit-frontend \
  --image gcr.io/PROJECT-ID/autocommit-frontend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### DigitalOcean App Platform

Create `app.yaml`:

```yaml
name: autocommit
services:
- name: backend
  source_dir: backend
  github:
    repo: your-username/autocommit
    branch: main
  run_command: gunicorn --bind 0.0.0.0:8080 app:app
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  envs:
  - key: DATABASE_URL
    value: ${db.DATABASE_URL}
  - key: GITHUB_TOKEN
    value: ${GITHUB_TOKEN}
    type: SECRET

- name: frontend
  source_dir: frontend
  github:
    repo: your-username/autocommit
    branch: main
  build_command: npm run build
  environment_slug: node-js
  instance_count: 1
  instance_size_slug: basic-xxs

databases:
- name: db
  engine: PG
  version: "13"
  size: basic-xs
```

## Database Configuration

### PostgreSQL Optimization

Edit `/etc/postgresql/13/main/postgresql.conf`:

```ini
# Memory settings
shared_buffers = 256MB
effective_cache_size = 1GB
work_mem = 4MB
maintenance_work_mem = 64MB

# Connection settings
max_connections = 100
listen_addresses = 'localhost'

# Logging
log_statement = 'all'
log_duration = on
log_min_duration_statement = 1000

# Performance
checkpoint_completion_target = 0.9
wal_buffers = 16MB
default_statistics_target = 100
```

### Database Backup

Create backup script `/opt/autocommit/scripts/backup.sh`:

```bash
#!/bin/bash

BACKUP_DIR="/opt/autocommit/backups"
DATE=$(date +%Y%m%d_%H%M%S)
DB_NAME="autocommit"

# Create backup directory
mkdir -p $BACKUP_DIR

# Create database backup
pg_dump -h localhost -U autocommit -d $DB_NAME > $BACKUP_DIR/autocommit_$DATE.sql

# Compress backup
gzip $BACKUP_DIR/autocommit_$DATE.sql

# Remove backups older than 30 days
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete

echo "Backup completed: autocommit_$DATE.sql.gz"
```

Add to crontab:

```bash
# Daily backup at 2 AM
0 2 * * * /opt/autocommit/scripts/backup.sh
```

## Security Configuration

### SSL/TLS Setup

#### Using Let's Encrypt

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Obtain certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

### Firewall Configuration

```bash
# Configure UFW
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

### Application Security

1. **Environment Variables**: Store sensitive data in environment variables
2. **Database Security**: Use strong passwords and restrict access
3. **API Rate Limiting**: Implement rate limiting for API endpoints
4. **Input Validation**: Validate all user inputs
5. **CORS Configuration**: Restrict cross-origin requests
6. **Security Headers**: Implement security headers in Nginx

## Monitoring and Logging

### Application Monitoring

#### Using Prometheus and Grafana

Create `monitoring/docker-compose.yml`:

```yaml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus
    container_name: prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.console.libraries=/etc/prometheus/console_libraries'
      - '--web.console.templates=/etc/prometheus/consoles'

  grafana:
    image: grafana/grafana
    container_name: grafana
    ports:
      - "3001:3000"
    volumes:
      - grafana_data:/var/lib/grafana
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin

volumes:
  prometheus_data:
  grafana_data:
```

### Log Management

#### Centralized Logging with ELK Stack

```yaml
version: '3.8'

services:
  elasticsearch:
    image: docker.elastic.co/elasticsearch/elasticsearch:8.5.0
    environment:
      - discovery.type=single-node
      - "ES_JAVA_OPTS=-Xms512m -Xmx512m"
    ports:
      - "9200:9200"
    volumes:
      - elasticsearch_data:/usr/share/elasticsearch/data

  logstash:
    image: docker.elastic.co/logstash/logstash:8.5.0
    volumes:
      - ./logstash.conf:/usr/share/logstash/pipeline/logstash.conf
    ports:
      - "5044:5044"
    depends_on:
      - elasticsearch

  kibana:
    image: docker.elastic.co/kibana/kibana:8.5.0
    ports:
      - "5601:5601"
    depends_on:
      - elasticsearch

volumes:
  elasticsearch_data:
```

### Health Checks

Create health check endpoints in your application:

```python
@app.route('/health')
def health_check():
    """Health check endpoint for load balancers."""
    try:
        # Check database connection
        db.session.execute('SELECT 1')
        
        # Check external services
        github_status = check_github_api()
        openai_status = check_openai_api()
        
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'services': {
                'database': 'up',
                'github': github_status,
                'openai': openai_status
            }
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'error': str(e),
            'timestamp': datetime.utcnow().isoformat()
        }), 503
```

## Backup and Recovery

### Automated Backup Strategy

1. **Database Backups**: Daily PostgreSQL dumps
2. **File Backups**: Application files and configurations
3. **Off-site Storage**: AWS S3, Google Cloud Storage, or similar
4. **Backup Verification**: Regular restore testing

### Recovery Procedures

#### Database Recovery

```bash
# Stop application
sudo systemctl stop autocommit

# Restore database
gunzip -c /opt/autocommit/backups/autocommit_20240115_020000.sql.gz | psql -h localhost -U autocommit -d autocommit

# Start application
sudo systemctl start autocommit
```

#### Full System Recovery

```bash
# Restore application files
tar -xzf /backups/autocommit_files_20240115.tar.gz -C /opt/autocommit

# Restore database
gunzip -c /backups/autocommit_db_20240115.sql.gz | psql -h localhost -U autocommit -d autocommit

# Restore configurations
cp /backups/nginx_autocommit /etc/nginx/sites-available/autocommit
cp /backups/autocommit.service /etc/systemd/system/

# Restart services
sudo systemctl daemon-reload
sudo systemctl restart autocommit nginx
```

## Performance Optimization

### Application Performance

1. **Database Indexing**: Add indexes for frequently queried columns
2. **Caching**: Implement Redis for session and data caching
3. **Connection Pooling**: Use connection pooling for database connections
4. **Async Processing**: Use Celery for background tasks

### Infrastructure Performance

1. **Load Balancing**: Use multiple application instances
2. **CDN**: Use CloudFlare or AWS CloudFront for static assets
3. **Database Optimization**: Tune PostgreSQL configuration
4. **Monitoring**: Implement comprehensive monitoring

### Scaling Strategies

#### Horizontal Scaling

```yaml
# docker-compose.scale.yml
version: '3.8'

services:
  backend:
    # ... existing configuration
    deploy:
      replicas: 3
    
  nginx:
    # ... existing configuration
    # Update upstream configuration for multiple backends
```

#### Vertical Scaling

- Increase CPU and memory allocation
- Optimize database configuration
- Use faster storage (NVMe SSD)

## Troubleshooting

### Common Issues

#### Application Won't Start

1. **Check logs**: `sudo journalctl -u autocommit -f`
2. **Verify environment**: Check `.env` file configuration
3. **Database connection**: Test database connectivity
4. **Dependencies**: Ensure all dependencies are installed

#### High Memory Usage

1. **Monitor processes**: `htop` or `ps aux`
2. **Check for memory leaks**: Use memory profiling tools
3. **Optimize queries**: Review database query performance
4. **Adjust worker count**: Reduce Gunicorn workers if needed

#### Slow Performance

1. **Database queries**: Use `EXPLAIN ANALYZE` for slow queries
2. **Add indexes**: Index frequently queried columns
3. **Enable caching**: Implement Redis caching
4. **Optimize frontend**: Minimize and compress assets

### Debugging Tools

1. **Application logs**: Check `/var/log/autocommit/`
2. **System logs**: `sudo journalctl -f`
3. **Database logs**: PostgreSQL logs in `/var/log/postgresql/`
4. **Nginx logs**: `/var/log/nginx/access.log` and `/var/log/nginx/error.log`

### Performance Monitoring

```bash
# Monitor system resources
htop
iotop
nethogs

# Monitor application performance
curl -s http://localhost:5000/health | jq
ab -n 1000 -c 10 http://localhost/api/repositories

# Monitor database performance
sudo -u postgres psql -c "SELECT * FROM pg_stat_activity;"
```

---

*This deployment guide is maintained by Alqudimi Technology. For additional support and enterprise deployment services, contact our team at enterprise@alqudimi.tech.*

