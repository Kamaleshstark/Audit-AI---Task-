# 🎯 FINAL FIX: "Failed to Fetch" Error

## Quick Fix (Run This Script)

```powershell
cd d:\task
.\COMPLETE-FIX.ps1
```

This script will:
- ✅ Check if backend is running
- ✅ Initialize database if needed
- ✅ Create/update .env.local file
- ✅ Verify everything is configured

---

## Manual Fix (Step by Step)

### Step 1: Make Sure Backend is Running

**Terminal 1:**
```powershell
cd d:\task
docker-compose up --build
```

**Wait for:** `INFO:     Uvicorn running on http://0.0.0.0:8000`

**✅ Keep this terminal running!**

---

### Step 2: Initialize Database

**Terminal 2 (NEW):**
```powershell
cd d:\task
docker-compose exec api python init_db.py
```

**Wait for:** `✅ Database initialized successfully!`

---

### Step 3: Fix Frontend Configuration

**Terminal 3 (NEW):**
```powershell
cd d:\task\frontend
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local
type .env.local
```

**Should show:** `NEXT_PUBLIC_API_BASE=http://localhost:8000`

---

### Step 4: Restart Frontend

**⚠️ IMPORTANT:** You MUST restart frontend after creating .env.local!

**In Terminal 3:**
```powershell
# Stop frontend (if running)
Ctrl + C

# Start again
npm run dev
```

**Wait for:** `Local: http://localhost:3000`

---

### Step 5: Test Login

1. Open browser: **http://localhost:3000**
2. Email: `agent@example.com`
3. Password: `password`
4. Click "Sign In"

**✅ Should work now!**

---

## 🔍 Diagnostic Test

Run this to check everything:

```powershell
cd d:\task
.\test-connection.ps1
```

This will test:
- ✅ Backend is running
- ✅ Database is initialized
- ✅ Frontend .env.local is correct
- ✅ Docker containers are running

---

## ✅ Verification Checklist

Before testing login:

- [ ] **Backend running:** Terminal 1 shows "Uvicorn running"
- [ ] **Backend accessible:** http://localhost:8000/docs opens (Swagger UI)
- [ ] **Database initialized:** `init_db.py` completed
- [ ] **Frontend .env.local:** Shows correct API URL
- [ ] **Frontend restarted:** After creating .env.local
- [ ] **Frontend running:** Terminal 3 shows "Local: http://localhost:3000"

---

## 🐛 Common Issues & Solutions

### Issue: Backend not running
**Solution:**
```powershell
cd d:\task
docker-compose up --build
```

### Issue: Database not initialized
**Solution:**
```powershell
cd d:\task
docker-compose exec api python init_db.py
```

### Issue: .env.local missing or wrong
**Solution:**
```powershell
cd d:\task\frontend
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local
# Then RESTART frontend!
```

### Issue: Frontend not restarted after .env.local
**Solution:**
```powershell
# Stop frontend (Ctrl+C)
# Start again:
npm run dev
```

---

## 🎉 Success!

When login works:
- ✅ No "Failed to fetch" error
- ✅ Redirects to dashboard
- ✅ Dashboard shows metrics

**You're all set! 🚀**
