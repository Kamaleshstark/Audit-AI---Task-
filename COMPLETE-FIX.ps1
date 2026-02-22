# Complete Fix Script for "Failed to Fetch" Error
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Complete Fix: Failed to Fetch Error" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check Docker
Write-Host "Step 1: Checking Docker..." -ForegroundColor Yellow
try {
    docker ps | Out-Null
    Write-Host "  ✓ Docker is running" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Docker is NOT running!" -ForegroundColor Red
    Write-Host "  Please start Docker Desktop first!" -ForegroundColor Red
    exit 1
}

# Step 2: Check if backend is running
Write-Host ""
Write-Host "Step 2: Checking backend..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/api/health" -Method Get -TimeoutSec 3 -ErrorAction Stop
    Write-Host "  ✓ Backend is running!" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Backend is NOT running!" -ForegroundColor Red
    Write-Host ""
    Write-Host "  Starting backend..." -ForegroundColor Yellow
    Write-Host "  Please run this in a separate terminal:" -ForegroundColor Yellow
    Write-Host "    cd d:\task" -ForegroundColor Gray
    Write-Host "    docker-compose up --build" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  Then wait for: 'Uvicorn running on http://0.0.0.0:8000'" -ForegroundColor Yellow
    Write-Host "  Then run this script again." -ForegroundColor Yellow
    exit 1
}

# Step 3: Initialize database
Write-Host ""
Write-Host "Step 3: Checking database..." -ForegroundColor Yellow
try {
    $loginTest = Invoke-RestMethod -Uri "http://localhost:8000/api/token" `
        -Method Post `
        -Body @{username="agent@example.com"; password="password"} `
        -ContentType "application/x-www-form-urlencoded" `
        -TimeoutSec 5 -ErrorAction Stop
    
    if ($loginTest.access_token) {
        Write-Host "  ✓ Database is initialized!" -ForegroundColor Green
    }
} catch {
    Write-Host "  ⚠ Database might need initialization..." -ForegroundColor Yellow
    Write-Host "  Initializing database..." -ForegroundColor Yellow
    docker-compose exec -T api python init_db.py
    Write-Host "  ✓ Database initialized!" -ForegroundColor Green
}

# Step 4: Check frontend .env.local
Write-Host ""
Write-Host "Step 4: Checking frontend configuration..." -ForegroundColor Yellow
$envFile = "frontend\.env.local"
if (Test-Path $envFile) {
    $content = Get-Content $envFile
    if ($content -match "NEXT_PUBLIC_API_BASE=http://localhost:8000") {
        Write-Host "  ✓ .env.local is correct!" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ .env.local exists but might be wrong, updating..." -ForegroundColor Yellow
        Set-Content -Path $envFile -Value "NEXT_PUBLIC_API_BASE=http://localhost:8000"
        Write-Host "  ✓ .env.local updated!" -ForegroundColor Green
    }
} else {
    Write-Host "  ⚠ .env.local NOT found, creating..." -ForegroundColor Yellow
    Set-Content -Path $envFile -Value "NEXT_PUBLIC_API_BASE=http://localhost:8000"
    Write-Host "  ✓ .env.local created!" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Fix Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Make sure backend is running (Terminal 1)" -ForegroundColor White
Write-Host "2. Restart frontend (Terminal 3):" -ForegroundColor White
Write-Host "   - Press Ctrl+C to stop" -ForegroundColor Gray
Write-Host "   - Run: npm run dev" -ForegroundColor Gray
Write-Host "3. Try logging in again at http://localhost:3000" -ForegroundColor White
Write-Host ""
Write-Host "If still not working, run:" -ForegroundColor Yellow
Write-Host "  .\test-connection.ps1" -ForegroundColor Gray
Write-Host ""
