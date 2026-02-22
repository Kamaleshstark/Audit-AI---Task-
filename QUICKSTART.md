# 🚀 Quick Start Guide - VSCode Local Setup

## Prerequisites Checklist

- [ ] **Docker Desktop** installed and running
- [ ] **Node.js 18+** installed (includes npm)
- [ ] **VSCode** open with project folder (`d:\task`)

## Option 1: Automated Setup (Recommended)

1. **Open PowerShell terminal in VSCode** (`` Ctrl + ` ``)

2. **Run the quick start script:**
   ```powershell
   .\start.ps1
   ```

3. **Wait for setup to complete** (~2-3 minutes on first run)

4. **In a NEW terminal**, start the frontend:
   ```powershell
   cd frontend
   npm install
   npm run dev
   ```

5. **Open browser:** http://localhost:3000

6. **Login with:**
   - Email: `agent@example.com`
   - Password: `password`

## Option 2: Manual Setup

### Step 1: Start Backend Services

```powershell
docker-compose up --build
```

**Keep this terminal running!**

### Step 2: Initialize Database (New Terminal)

```powershell
docker-compose exec api python init_db.py
```

### Step 3: Setup Frontend (New Terminal)

```powershell
cd frontend
npm install
```

Create `frontend/.env.local`:
```env
NEXT_PUBLIC_API_BASE=http://localhost:8000
```

Start frontend:
```powershell
npm run dev
```

### Step 4: Access Application

- Frontend: http://localhost:3000
- Backend API Docs: http://localhost:8000/docs

## Default Login Credentials

| Role | Email | Password |
|------|-------|----------|
| Agent | agent@example.com | password |
| Manager | manager@example.com | password |
| CXO | cxo@example.com | password |
| Admin | admin@example.com | password |

## Troubleshooting

### Port Already in Use
```powershell
# Stop all services
docker-compose down

# Check what's using ports
netstat -ano | findstr :8000
netstat -ano | findstr :3000
```

### Frontend Can't Connect to Backend
1. Check backend is running: http://localhost:8000/docs
2. Verify `.env.local` exists in `frontend/` folder
3. Restart frontend dev server

### Database Errors
```powershell
# Reset database
docker-compose down -v
docker-compose up -d
docker-compose exec api python init_db.py
```

## Stopping Services

```powershell
# Stop all services
docker-compose down

# Stop and remove volumes (clean slate)
docker-compose down -v
```

## Need Help?

Check the full [README.md](README.md) for detailed documentation.
