# Test Backend Connection
Write-Host "Testing backend connection..." -ForegroundColor Yellow
Write-Host ""

# Test health endpoint
Write-Host "1. Testing health endpoint..." -ForegroundColor Cyan
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/api/health" -Method Get
    Write-Host "   ✓ Health check: $($health.status)" -ForegroundColor Green
} catch {
    Write-Host "   ✗ Health check failed: $_" -ForegroundColor Red
    Write-Host "   Backend might not be running!" -ForegroundColor Red
    exit 1
}

# Test login endpoint
Write-Host ""
Write-Host "2. Testing login endpoint..." -ForegroundColor Cyan
try {
    $body = @{
        username = "agent@example.com"
        password = "password"
    }
    $login = Invoke-RestMethod -Uri "http://localhost:8000/api/token" -Method Post -Body $body -ContentType "application/x-www-form-urlencoded"
    Write-Host "   ✓ Login test successful!" -ForegroundColor Green
    Write-Host "   Token received: $($login.access_token.Substring(0, 20))..." -ForegroundColor Gray
} catch {
    Write-Host "   ✗ Login test failed: $_" -ForegroundColor Red
    Write-Host "   Make sure database is initialized!" -ForegroundColor Yellow
    Write-Host "   Run: docker-compose exec api python init_db.py" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Backend Test Complete" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
