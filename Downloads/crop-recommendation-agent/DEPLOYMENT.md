# Deployment Guide - Crop Recommendation Agent

This guide covers deployment options for the AI-powered Crop Recommendation Agent.

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Cloud Deployment](#cloud-deployment)
4. [Production Considerations](#production-considerations)

---

## Local Development

### Prerequisites
- Python 3.11+
- Node.js 20+
- Git

### Backend Setup

```bash
# Navigate to project directory
cd crop-recommendation-agent

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r backend/requirements.txt

# Run the backend server
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

The frontend will be available at:
- http://localhost:5173

---

## Docker Deployment

### Using Docker Compose (Recommended)

```bash
# Build and start all services
docker-compose up --build

# Run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

### Manual Docker Build

```bash
# Build backend image
docker build -f docker/Dockerfile.backend -t crop-agent-backend .

# Build frontend image
docker build -f docker/Dockerfile.frontend -t crop-agent-frontend .

# Run backend container
docker run -d \
  -p 8000:8000 \
  -v $(pwd)/models:/app/models:ro \
  -v $(pwd)/data:/app/data:ro \
  -e SECRET_KEY=your-secret-key \
  --name crop-agent-backend \
  crop-agent-backend

# Run frontend container
docker run -d \
  -p 80:80 \
  --name crop-agent-frontend \
  crop-agent-frontend
```

---

## Cloud Deployment

### AWS Deployment

#### Option 1: AWS Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize EB application
eb init -p docker crop-recommendation-agent

# Create environment
eb create crop-agent-env

# Deploy
eb deploy

# Open application
eb open
```

#### Option 2: AWS ECS (Elastic Container Service)

1. Create ECS cluster
2. Create task definition with container images
3. Create service
4. Configure load balancer

```bash
# Push images to ECR
aws ecr create-repository --repository-name crop-agent-backend
aws ecr create-repository --repository-name crop-agent-frontend

# Tag and push images
docker tag crop-agent-backend:latest <account-id>.dkr.ecr.<region>.amazonaws.com/crop-agent-backend:latest
docker tag crop-agent-frontend:latest <account-id>.dkr.ecr.<region>.amazonaws.com/crop-agent-frontend:latest

docker push <account-id>.dkr.ecr.<region>.amazonaws.com/crop-agent-backend:latest
docker push <account-id>.dkr.ecr.<region>.amazonaws.com/crop-agent-frontend:latest
```

#### Option 3: AWS EC2

```bash
# Launch EC2 instance (t3.medium recommended)
# SSH into instance
ssh -i your-key.pem ubuntu@your-instance-ip

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Clone repository
git clone <your-repo-url>
cd crop-recommendation-agent

# Start application
docker-compose up -d
```

### Render Deployment

1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Select "Docker" as the environment
4. Set environment variables:
   - `SECRET_KEY`: Your secret key
   - `PYTHONPATH`: `/app`
5. Deploy

### Railway Deployment

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Initialize project
railway init

# Deploy
railway up
```

### Vercel Deployment (Frontend Only)

```bash
# Install Vercel CLI
npm install -g vercel

# Navigate to frontend
cd frontend

# Deploy
vercel --prod
```

---

## Production Considerations

### Security

1. **Change Secret Key**
   ```bash
   # Generate new secret key
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

2. **Use HTTPS**
   - Configure SSL certificates
   - Use reverse proxy (Nginx/Traefik)

3. **Environment Variables**
   ```bash
   # Create .env file
   cp .env.example .env
   
   # Edit with production values
   nano .env
   ```

4. **Firewall Configuration**
   ```bash
   # Allow only necessary ports
   sudo ufw allow 80/tcp
   sudo ufw allow 443/tcp
   sudo ufw allow 22/tcp
   sudo ufw enable
   ```

### Performance

1. **Enable Gzip Compression**
   - Already configured in Nginx

2. **Use CDN for Static Assets**
   - CloudFlare
   - AWS CloudFront

3. **Database Optimization** (if using)
   - Use connection pooling
   - Enable query caching

4. **Monitoring**
   - Set up logging (ELK stack)
   - Use monitoring tools (Prometheus + Grafana)

### Scaling

1. **Horizontal Scaling**
   ```yaml
   # docker-compose.scale.yml
   version: '3.8'
   services:
     backend:
       deploy:
         replicas: 3
   ```

2. **Load Balancing**
   - Use Nginx or HAProxy
   - Configure health checks

3. **Auto-scaling** (AWS)
   - Configure Auto Scaling Groups
   - Set up CloudWatch alarms

### Backup

1. **Model Files**
   ```bash
   # Backup models
   tar -czf models-backup-$(date +%Y%m%d).tar.gz models/
   
   # Upload to S3
   aws s3 cp models-backup-*.tar.gz s3://your-bucket/backups/
   ```

2. **Database** (if using)
   ```bash
   # Automated daily backups
   0 2 * * * /path/to/backup-script.sh
   ```

### CI/CD Pipeline

#### GitHub Actions

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Build and Push Images
      run: |
        docker build -f docker/Dockerfile.backend -t crop-agent-backend .
        docker build -f docker/Dockerfile.frontend -t crop-agent-frontend .
    
    - name: Deploy to Production
      run: |
        # Add deployment commands
```

---

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Find process using port
   sudo lsof -i :8000
   
   # Kill process
   sudo kill -9 <PID>
   ```

2. **Permission Denied**
   ```bash
   # Fix permissions
   sudo chown -R $USER:$USER .
   ```

3. **Out of Memory**
   ```bash
   # Increase Docker memory limit
   docker-compose up -d --memory=2g
   ```

4. **Model Loading Error**
   ```bash
   # Check model files exist
   ls -la models/
   
   # Retrain models if needed
   python notebooks/model_training.ipynb
   ```

### Health Checks

```bash
# Check backend health
curl http://localhost:8000/health

# Check API endpoints
curl http://localhost:8000/crops

# Test prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"N":90,"P":42,"K":43,"temperature":20.8,"humidity":82,"ph":6.5,"rainfall":202.9}'
```

---

## Support

For deployment issues:
1. Check logs: `docker-compose logs -f`
2. Review documentation
3. Open an issue on GitHub

---

**Happy Farming! 🌾**
