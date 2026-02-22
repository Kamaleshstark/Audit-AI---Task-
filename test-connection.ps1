# Test Connection Script - Diagnose "Failed to Fetch" Error
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Testing Backend Connection" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Test 1: Check if backend is running
Write-Host "Test 1: Checking if backend is running..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/api/health" -Method Get -TimeoutSec 5
    Write-Host "  ✓ Backend is running!" -ForegroundColor Green
    Write-Host "    Status: $($health.status)" -ForegroundColor Gray
} catch {
    Write-Host "  ✗ Backend is NOT running!" -ForegroundColor Red
    Write-Host "    Error: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "  SOLUTION: Start backend with:" -ForegroundColor Yellow
    Write-Host "    cd d:\task" -ForegroundColor Gray
    Write-Host "    docker-compose up --build" -ForegroundColor Gray
    exit 1
}

Write-Host ""

# Test 2: Check if database is initialized
Write-Host "Test 2: Checking if database is initialized..." -ForegroundColor Yellow
try {
    $loginTest = Invoke-RestMethod -Uri "http://localhost:8000/api/token" `
        -Method Post `
        -Body @{username="agent@example.com"; password="password"} `
        -ContentType "application/x-www-form-urlencoded" `
        -TimeoutSec 5
    
    if ($loginTest.access_token) {
        Write-Host "  ✓ Database is initialized!" -ForegroundColor Green
        Write-Host "    Login test successful!" -ForegroundColor Gray
    }
} catch {
    Write-Host "  ✗ Database might not be initialized!" -ForegroundColor Red
    Write-Host "    Error: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "  SOLUTION: Initialize database with:" -ForegroundColor Yellow
    Write-Host "    cd d:\task" -ForegroundColor Gray
    Write-Host "    docker-compose exec api python init_db.py" -ForegroundColor Gray
}

Write-Host ""

# Test 3: Check frontend .env.local file
Write-Host "Test 3: Checking frontend configuration..." -ForegroundColor Yellow
$envFile = "frontend\.env.local"
if (Test-Path $envFile) {
    $content = Get-Content $envFile
    Write-Host "  ✓ .env.local exists" -ForegroundColor Green
    Write-Host "    Content: $content" -ForegroundColor Gray
    
    if ($content -match "NEXT_PUBLIC_API_BASE=http://localhost:8000") {
        Write-Host "  ✓ API URL is correct!" -ForegroundColor Green
    } else {
        Write-Host "  ✗ API URL might be wrong!" -ForegroundColor Red
        Write-Host ""
        Write-Host "  SOLUTION: Update .env.local:" -ForegroundColor Yellow
        Write-Host "    cd d:\task\frontend" -ForegroundColor Gray
        Write-Host "    echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local" -ForegroundColor Gray
    }
} else {
    Write-Host "  ✗ .env.local file NOT found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "  SOLUTION: Create .env.local:" -ForegroundColor Yellow
    Write-Host "    cd d:\task\frontend" -ForegroundColor Gray
    Write-Host "    echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local" -ForegroundColor Gray
}

Write-Host ""

# Test 4: Check Docker containers
Write-Host "Test 4: Checking Docker containers..." -ForegroundColor Yellow
try {
    $containers = docker ps --format "{{.Names}}" 2>&1
    if ($containers -match "auditai_api") {
        Write-Host "  ✓ Backend container is running!" -ForegroundColor Green
    } else {
        Write-Host "  ✗ Backend container is NOT running!" -ForegroundColor Red
    }
} catch {
    Write-Host "  ⚠ Could not check Docker containers" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Test Complete" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "If all tests passed, try logging in again!" -ForegroundColor Green
Write-Host "If tests failed, follow the SOLUTIONS above." -ForegroundColor Yellow
Write-Host ""
