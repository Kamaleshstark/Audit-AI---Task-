# Complete Fix Script for TailwindCSS Error
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Fixing TailwindCSS Installation" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Stop any running processes
Write-Host "Step 1: Cleaning up..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    Write-Host "  Removing node_modules..." -ForegroundColor Gray
    Remove-Item -Recurse -Force node_modules -ErrorAction SilentlyContinue
}

if (Test-Path "package-lock.json") {
    Write-Host "  Removing package-lock.json..." -ForegroundColor Gray
    Remove-Item -Force package-lock.json -ErrorAction SilentlyContinue
}

if (Test-Path ".next") {
    Write-Host "  Removing .next cache..." -ForegroundColor Gray
    Remove-Item -Recurse -Force .next -ErrorAction SilentlyContinue
}

# Step 2: Clear npm cache
Write-Host ""
Write-Host "Step 2: Clearing npm cache..." -ForegroundColor Yellow
npm cache clean --force

# Step 3: Install dependencies
Write-Host ""
Write-Host "Step 3: Installing dependencies..." -ForegroundColor Yellow
Write-Host "  This may take 2-3 minutes..." -ForegroundColor Gray
npm install

# Step 4: Verify TailwindCSS
Write-Host ""
Write-Host "Step 4: Verifying installation..." -ForegroundColor Yellow
$tailwindCheck = npm list tailwindcss 2>&1
if ($tailwindCheck -match "tailwindcss@") {
    Write-Host "  ✓ TailwindCSS installed successfully" -ForegroundColor Green
} else {
    Write-Host "  ✗ TailwindCSS not found, installing manually..." -ForegroundColor Red
    npm install -D tailwindcss@3.4.1 postcss@8.4.35 autoprefixer@10.4.17
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Installation Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Now run: npm run dev" -ForegroundColor Cyan
Write-Host ""
