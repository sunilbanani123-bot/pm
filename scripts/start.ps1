# Build and start the Docker container on Windows
$ErrorActionPreference = "Stop"

$projectRoot = (Get-Item (Split-Path -Parent $PSCommandPath)).Parent.FullName
$backendDir = "$projectRoot\backend"
$frontendDir = "$projectRoot\frontend"

Write-Host "Building frontend..." -ForegroundColor Green
cd $frontendDir
npm run build
if ($LASTEXITCODE -ne 0) {
    Write-Host "Frontend build failed." -ForegroundColor Red
    exit 1
}

Write-Host "Copying frontend to backend static..." -ForegroundColor Green
Copy-Item -Path "$frontendDir\out\*" -Destination "$backendDir\static\" -Recurse -Force

cd $projectRoot

Write-Host "Building Docker image..." -ForegroundColor Green
docker build -t pm-app:latest $backendDir

Write-Host "Starting container..." -ForegroundColor Green
docker run -d `
  --name pm-app `
  -p 8000:8000 `
  -v ${backendDir}\kanban.db:/app/kanban.db `
  pm-app:latest

Write-Host "Container started. Access the app at http://localhost:8000" -ForegroundColor Green
Start-Sleep -Seconds 3
