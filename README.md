# Flask Docker Application

A production-ready Flask web application configured for Digital Ocean App Platform deployment using Docker.

## Project Structure

```
flask-app/
├── Dockerfile              # Multi-stage Docker build
├── docker-compose.yml      # Local development setup
├── requirements.txt        # Python dependencies
├── app.py                 # Flask application
├── config.py              # Environment-based configuration
└── README.md              # This file
```

## Features

- **Production-ready**: Multi-stage Docker build for optimization
- **Security**: Non-root user, minimal base image
- **Health checks**: Built-in health endpoint for monitoring
- **Environment-based config**: Development/production configurations
- **Proper logging**: Structured logging with configurable levels
- **Digital Ocean optimized**: Port 8080, gunicorn WSGI server

## Local Development

### Prerequisites

- Docker and Docker Compose installed
- Git (optional)

### Running with Docker Compose

1. **Clone or navigate to the project directory:**
   ```bash
   cd flask-app
   ```

2. **Start the application:**
   ```bash
   docker-compose up --build
   ```

3. **Access the application:**
   - Main app: http://localhost:8080
   - Health check: http://localhost:8080/health
   - API info: http://localhost:8080/api/info

4. **Development mode (faster iteration):**
   ```bash
   docker-compose --profile dev up flask-dev
   ```
   This runs on port 5000 with live code reloading.

### Running with Docker only

```bash
# Build the image
docker build -t flask-app .

# Run the container
docker run -p 8080:8080 -e FLASK_ENV=development flask-app
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLASK_ENV` | Environment (development/production) | `development` |
| `SECRET_KEY` | Flask secret key | `dev-secret-key` |
| `LOG_LEVEL` | Logging level (DEBUG/INFO/WARNING/ERROR) | `INFO` |
| `HOST` | Host to bind to | `0.0.0.0` |
| `PORT` | Port to run on | `8080` |

## Digital Ocean App Platform Deployment

### Method 1: GitHub Integration (Recommended)

1. **Push code to GitHub repository**

2. **Create new App on Digital Ocean:**
   - Go to Apps in Digital Ocean control panel
   - Click "Create App"
   - Connect your GitHub repository
   - Select the branch to deploy

3. **Configure the app:**
   - **Source**: Your GitHub repository
   - **Branch**: main (or your preferred branch)
   - **Autodeploy**: Enable for automatic deployments

4. **App settings:**
   - **Build Command**: Leave empty (uses Dockerfile)
   - **Run Command**: Leave empty (uses Dockerfile CMD)
   - **Environment Variables**:
     ```
     FLASK_ENV=production
     SECRET_KEY=your-production-secret-key
     LOG_LEVEL=INFO
     ```

5. **Resource settings:**
   - **Instance Type**: Basic ($5/month recommended for testing)
   - **Instance Count**: 1 (scale as needed)

### Method 2: Docker Hub Deployment

1. **Build and push to Docker Hub:**
   ```bash
   docker build -t yourusername/flask-app .
   docker push yourusername/flask-app
   ```

2. **Create App from Docker image:**
   - Select "Docker Hub" as source
   - Enter image: `yourusername/flask-app:latest`

### Health Check Configuration

Digital Ocean will automatically detect the health check endpoint at `/health`. The app includes:

- **Endpoint**: `/health`
- **Response**: JSON with status and timestamp
- **Docker health check**: Built into Dockerfile
- **Kubernetes readiness/liveness**: Compatible

### Production Considerations

1. **Environment Variables**: Set `SECRET_KEY` to a secure random value
2. **Scaling**: Increase instance count based on traffic
3. **Database**: Add database service if needed
4. **Monitoring**: Use Digital Ocean monitoring or external tools
5. **Logs**: Access via Digital Ocean console or integrate log management

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Root endpoint with app info |
| `/health` | GET | Health check for monitoring |
| `/api/info` | GET | API and environment information |

## Development Tips

### Local Development without Docker

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export FLASK_ENV=development
export SECRET_KEY=dev-secret-key

# Run the application
python app.py
```

### Debugging

1. **View logs:**
   ```bash
   docker-compose logs -f flask-app
   ```

2. **Shell into container:**
   ```bash
   docker-compose exec flask-app /bin/bash
   ```

3. **Test health endpoint:**
   ```bash
   curl http://localhost:8080/health
   ```

## Security Features

- **Non-root user**: Container runs as `appuser`
- **Minimal base image**: python:3.11-slim
- **No unnecessary packages**: Clean multi-stage build
- **Environment-based secrets**: Configurable via environment variables
- **Health checks**: Monitor application health

## Troubleshooting

### Common Issues

1. **Port already in use**: Change port in docker-compose.yml
2. **Build fails**: Check Docker version and available disk space
3. **Health check fails**: Verify the `/health` endpoint responds
4. **App won't start**: Check environment variables and logs

### Digital Ocean Specific

1. **Build timeout**: Optimize Dockerfile or contact support
2. **Health check fails**: Ensure `/health` endpoint is accessible
3. **Environment variables**: Verify all required variables are set
4. **Resource limits**: Monitor CPU/memory usage and scale accordingly

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes and test locally
4. Update documentation if needed
5. Submit a pull request