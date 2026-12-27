
# Flask Application with Docker

## Project Description
This project demonstrates how to containerize a Python Flask
web application using Docker.

## Technologies Used
- Python
- Flask
- Docker
- Gunicorn

## Project Structure
- app.py: Flask application
- requirements.txt: Python dependencies
- Dockerfile: Docker image configuration
- .dockerignore: Files excluded from the build context
- screenshots/: Project evidence

## Build Docker Image

docker build -t flask-docker-app .

## Run Docker Container

docker run -d -p 8080:5000 --name flask-container flask-docker-app

## Access Application

http://localhost:8080

## Health Check

http://localhost:8080/health

## Container Management

View containers:
docker ps

View logs:
docker logs flask-container

Stop container:
docker stop flask-container

Start container:
docker start flask-container

Remove container:
docker rm -f flask-container

## Optimization
- Used python:3.12-slim as the base image.
- Used Docker layer caching.
- Installed dependencies before copying application code.
- Used pip --no-cache-dir.
- Configured a non-root application user.
