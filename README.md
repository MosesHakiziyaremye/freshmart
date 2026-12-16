
# FreshMart Supermarket Management System

## Technologies
- HTML, CSS and JavaScript
- Python FastAPI
- PostgreSQL
- Docker and Docker Compose
- Jenkins
- GitHub Actions
- Kubernetes and Minikube
- Helm

## Run the application

```cmd
docker compose up --build -d
```

## Access the application

Frontend:
http://localhost:8080

Backend:
http://localhost:8000/docs

## Check containers

```cmd
docker compose ps
```

## Run tests

```cmd
docker compose run --rm backend pytest -q
```

## Run security scanning

```cmd
docker compose run --rm backend bandit -r app -ll
```

## Stop application

```cmd
docker compose down
```
