# Project 4: Docker Compose — Multi-Container Web Application

## Architecture
```
Browser → Port 80
           ↓
        [Nginx]         Reverse Proxy
           ↓
      [Flask App]       Python Web Application
           ↓
        [Redis]         Cache & Visit Counter
```

## What You Will Learn
- Docker Compose for multi-container orchestration
- Container networking (inter-container communication)
- Volumes for data persistence
- Nginx as a reverse proxy
- Service dependencies with `depends_on`

## How to Run

```bash
git clone https://github.com/adarsh8815/fresher-04-docker-compose-webapp
cd fresher-04-docker-compose-webapp

# Start all containers
docker-compose up -d

# Check status
docker-compose ps

# Open in browser
open http://localhost
# or: curl http://localhost

# View logs
docker-compose logs -f           # All containers
docker-compose logs -f webapp    # Flask only
docker-compose logs -f nginx     # Nginx only

# Stop everything
docker-compose down
```

## Key Docker Compose Commands

```bash
docker-compose up -d              # Start in background
docker-compose down               # Stop and remove containers
docker-compose down -v            # Also remove volumes
docker-compose ps                 # Show container status
docker-compose logs -f            # Stream logs
docker-compose restart webapp     # Restart one service
docker-compose exec webapp bash   # Shell into a container
docker-compose build              # Rebuild images
```

## Concepts Covered

| Concept | Description |
|---------|-------------|
| `services` | Each container is a service |
| `networks` | Containers on the same network can talk |
| `volumes` | Persist data across container restarts |
| `depends_on` | Control startup order |
| `environment` | Pass env vars to containers |
| `build` | Build image from Dockerfile |

## Resume Line
> "Built a multi-container application using Docker Compose with Flask, Redis, and Nginx reverse proxy. Configured container networking, volume persistence, and health checks."
