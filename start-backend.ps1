# Complete Backend Startup Script
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Starting Audit AI Backend" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Docker
Write-Host "Checking Docker..." -ForegroundColor Yellow
try {
    docker ps | Out-Null
    Write-Host "✓ Docker is running" -ForegroundColor Green
} catch {
    Write-Host "✗ Docker is not running!" -ForegroundColor Red
    Write-Host "Please start Docker Desktop first!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Starting Docker services..." -ForegroundColor Yellow
Write-Host "This may take 2-3 minutes on first run..." -ForegroundColor Gray
Write-Host ""

# Start services
docker-compose up -d --build

Write-Host ""
Write-Host "Waiting for services to be ready..." -ForegroundColor Yellow
Start-Sleep -Seconds 15

Write-Host ""
Write-Host "Checking backend health..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/api/health" -UseBasicParsing -TimeoutSec 5
    if ($response.StatusCode -eq 200) {
        Write-Host "✓ Backend is running!" -ForegroundColor Green
    }
} catch {
    Write-Host "⚠ Backend might still be starting..." -ForegroundColor Yellow
    Write-Host "  Check logs: docker-compose logs api" -ForegroundColor Gray
}

Write-Host ""
Write-Host "Initializing database..." -ForegroundColor Yellow
docker-compose exec -T api python init_db.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Backend Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Backend API: http://localhost:8000" -ForegroundColor Cyan
Write-Host "API Docs: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "View logs: docker-compose logs -f api" -ForegroundColor Yellow
Write-Host "Stop services: docker-compose down" -ForegroundColor Yellow
Write-Host ""
