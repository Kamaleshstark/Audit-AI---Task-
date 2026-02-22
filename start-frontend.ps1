# Frontend Startup Script
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Starting Audit AI Frontend" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if .env.local exists
if (-not (Test-Path "frontend\.env.local")) {
    Write-Host "Creating .env.local file..." -ForegroundColor Yellow
    Set-Content -Path "frontend\.env.local" -Value "NEXT_PUBLIC_API_BASE=http://localhost:8000"
    Write-Host "✓ Created .env.local" -ForegroundColor Green
} else {
    Write-Host "✓ .env.local already exists" -ForegroundColor Green
}

Write-Host ""
Write-Host "Checking if node_modules exists..." -ForegroundColor Yellow
if (-not (Test-Path "frontend\node_modules")) {
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    Set-Location frontend
    npm install
    Set-Location ..
    Write-Host "✓ Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "✓ Dependencies already installed" -ForegroundColor Green
}

Write-Host ""
Write-Host "Starting frontend dev server..." -ForegroundColor Yellow
Write-Host ""
Set-Location frontend
npm run dev
