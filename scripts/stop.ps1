# Stop and remove the Docker container on Windows
$ErrorActionPreference = "SilentlyContinue"

Write-Host "Stopping container..." -ForegroundColor Yellow
docker container stop pm-app

Write-Host "Removing container..." -ForegroundColor Yellow
docker container rm pm-app

Write-Host "Container stopped and removed." -ForegroundColor Green
