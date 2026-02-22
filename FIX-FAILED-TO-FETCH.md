# 🔧 Fix "Failed to Fetch" Error - Complete Solution

## The Problem
"Failed to fetch" means the frontend **cannot connect** to the backend API.

---

## ✅ Step-by-Step Fix

### Step 1: Verify Backend is Running

**Open Terminal 1** (where you ran `docker-compose up`)

**Check for this line:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**✅ If you see this → Backend is running**
**❌ If you DON'T see this → Backend is NOT running**

**If backend is not running:**
```powershell
cd d:\task
docker-compose up --build
```

---

### Step 2: Test Backend Directly in Browser

**Open your browser** and go to:
```
http://localhost:8000/docs
```

**✅ If you see Swagger UI (API documentation) → Backend is working**
**❌ If you see error or can't connect → Backend is NOT working**

**If backend doesn't work:**
1. Check Docker Desktop is running
2. Restart backend: `docker-compose down` then `docker-compose up --build`
3. Wait 2-3 minutes for services to start

---

### Step 3: Verify Database is Initialized

**Open a NEW terminal** and run:
```powershell
cd d:\task
docker-compose exec api python init_db.py
```

**✅ Should show:** "Database initialized successfully!"

**If users don't exist, login will fail!**

---

### Step 4: Check Frontend Environment File

**Open a NEW terminal** and run:
```powershell
cd d:\task\frontend
type .env.local
```

**✅ Should show:** `NEXT_PUBLIC_API_BASE=http://localhost:8000`

**❌ If file doesn't exist or shows wrong URL:**

**Create/Update the file:**
```powershell
cd d:\task\frontend
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local
type .env.local
```

**✅ Verify it shows:** `NEXT_PUBLIC_API_BASE=http://localhost:8000`

---

### Step 5: Restart Frontend After Creating .env.local

**⚠️ IMPORTANT:** After creating/updating `.env.local`, you MUST restart frontend!

**In Terminal 3 (frontend terminal):**
1. Press `Ctrl + C` to stop
2. Wait for it to stop
3. Run: `npm run dev`
4. Wait for: `Local: http://localhost:3000`

---

### Step 6: Test Login Again

1. Open browser: http://localhost:3000
2. Email: `agent@example.com`
3. Password: `password`
4. Click "Sign In"

**✅ Should work now!**

---

## 🔍 Advanced Troubleshooting

### Check 1: Browser Console (F12)

1. Open browser DevTools (Press F12)
2. Go to **Console** tab
3. Try to login
4. Look for errors

**Common errors:**
- `Failed to fetch` → Backend not running or wrong URL
- `CORS error` → Backend CORS not configured (shouldn't happen)
- `Network error` → Backend not accessible

### Check 2: Network Tab

1. Open browser DevTools (Press F12)
2. Go to **Network** tab
3. Try to login
4. Look for request to `http://localhost:8000/api/token`

**What to check:**
- ✅ Request appears → Frontend is trying to connect
- ✅ Status 200 → Login successful!
- ❌ Status 404 → Wrong endpoint URL
- ❌ Status 500 → Backend error
- ❌ Failed/Red → Backend not running

### Check 3: Test Backend API Directly

**Open a NEW terminal** and run:
```powershell
curl -X POST "http://localhost:8000/api/token" -H "Content-Type: application/x-www-form-urlencoded" -d "username=agent@example.com&password=password"
```

**✅ Should return JSON with `access_token`**
**❌ If error → Backend has issues**

---

## 🛠️ Complete Reset (If Nothing Works)

### Step 1: Stop Everything

**Terminal 1 (Backend):**
```powershell
Ctrl + C
docker-compose down
```

**Terminal 3 (Frontend):**
```powershell
Ctrl + C
```

### Step 2: Clean Start Backend

**Terminal 1:**
```powershell
cd d:\task
docker-compose down -v
docker-compose up --build
```

**Wait for:** `Uvicorn running on http://0.0.0.0:8000`

### Step 3: Initialize Database

**Terminal 2 (NEW):**
```powershell
cd d:\task
docker-compose exec api python init_db.py
```

**Wait for:** `✅ Database initialized successfully!`

### Step 4: Setup Frontend

**Terminal 3 (NEW):**
```powershell
cd d:\task\frontend
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local
npm run dev
```

**Wait for:** `Local: http://localhost:3000`

### Step 5: Test

1. Open: http://localhost:8000/docs (should show Swagger UI)
2. Open: http://localhost:3000 (should show login page)
3. Login: `agent@example.com` / `password`

**✅ Should work now!**

---

## ✅ Success Checklist

Before testing login, verify ALL of these:

- [ ] **Backend running:** Terminal 1 shows "Uvicorn running"
- [ ] **Backend accessible:** http://localhost:8000/docs opens
- [ ] **Database initialized:** `init_db.py` completed successfully
- [ ] **Frontend .env.local exists:** Shows correct API URL
- [ ] **Frontend restarted:** After creating .env.local
- [ ] **Frontend running:** Terminal 3 shows "Local: http://localhost:3000"
- [ ] **Browser console:** No CORS errors (F12 → Console)

---

## 🎯 Quick Diagnostic Commands

**Copy-paste these to check everything:**

```powershell
# Check backend is running
curl http://localhost:8000/api/health

# Check database has users
docker-compose exec api python -c "from app.database import SessionLocal; from app import models; db = SessionLocal(); print(f'Users: {db.query(models.User).count()}')"

# Check frontend env file
cd d:\task\frontend
type .env.local

# Test login endpoint
curl -X POST "http://localhost:8000/api/token" -H "Content-Type: application/x-www-form-urlencoded" -d "username=agent@example.com&password=password"
```

---

## 📞 Still Not Working?

1. **Check Docker Desktop is running** (system tray)
2. **Check all 3 terminals are running:**
   - Terminal 1: Backend (`docker-compose up`)
   - Terminal 2: Database initialized
   - Terminal 3: Frontend (`npm run dev`)
3. **Check browser console** (F12) for specific errors
4. **Try incognito/private window** (rules out cache issues)
5. **Check Windows Firewall** isn't blocking ports

---

## 🎉 Expected Result

**When working correctly:**
- ✅ Login page loads
- ✅ Enter credentials
- ✅ Click "Sign In"
- ✅ **NO "Failed to fetch" error**
- ✅ Redirects to dashboard
- ✅ Dashboard shows metrics

---

**Follow these steps in order - one of them will fix the issue!**
