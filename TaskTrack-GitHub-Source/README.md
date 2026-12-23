# TaskTrack

TaskTrack is a lightweight task-management web application. Users can add tasks, mark them complete, undo completion, and delete tasks. It also exposes a small JSON API and a health endpoint.

## Technology stack
- Python 3.12
- Flask 3.1
- Docker and Docker Compose
- GitHub Actions

## Run with Docker
Prerequisite: Docker Desktop (or Docker Engine with the Compose plugin).

```bash
git clone https://github.com/YOUR-USERNAME/tasktrack.git
cd tasktrack
docker compose up --build -d
```

Open **http://localhost:5000** in your browser.

## Test the application
- UI: add a task, mark it Done, then Delete it.
- Health check: `http://localhost:5000/health`
- List tasks: `GET http://localhost:5000/api/tasks`
- Create a task:
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Prepare OS lab submission"}'
```

## Stop and clean up
```bash
docker compose down
```
To also remove the built image:
```bash
docker image rm tasktrack:latest
```

## Configuration
The application listens on container port `5000`, mapped to host port `5000`. No environment variables are required. Change the left side of the Compose port mapping if host port 5000 is already occupied.

## Repository structure
- `src/app.py`: Flask application, UI, API routes, and health endpoint.
- `Dockerfile`: reproducible image build and runtime configuration.
- `.dockerignore` / `.gitignore`: exclude unnecessary and generated files.
- `docs/notes.md`: technical reflection.
- `.github/workflows/docker.yml`: CI image build.

## Attribution
This project was created as an original educational project for the OS Lab Docker & GitHub assignment. It is not based on an external open-source project.

## Production Deployment

TaskTrack was deployed successfully using Render with Docker.

**Production URL:**  
https://tasktrack-docker-github.onrender.com/

**Health Check URL:**  
https://tasktrack-docker-github.onrender.com/health

**Deployment Configuration:**
- Platform: Render
- Deployment Type: Docker Web Service
- Branch: main
- Root Directory: TaskTrack-GitHub-Source
- Dockerfile: Dockerfile
- Port: 5000
- Health Check Path: /health
- Instance Plan: Free

**Deployment Result:**  
The Docker image was built successfully, and the application became accessible through its public URL. The health check endpoint returned:

```json
{
  "service": "TaskTrack",
  "status": "ok"
}
```

**Note:** This deployment uses Render Web Service, not a traditional VPS.
