# 🚀 Quick Start - Complete Working Setup

## Fix "Failed to Fetch" Error - Complete Guide

### ⚡ Fast Method (Automated Scripts)

#### Step 1: Start Backend (Terminal 1)

```powershell
cd d:\task
.\start-backend.ps1
```

**Wait for:**
- ✅ "Backend is running!"
- ✅ "Database initialized successfully!"

#### Step 2: Test Backend (Optional)

```powershell
.\test-backend.ps1
```

Should show:
- ✅ Health check: ok
- ✅ Login test successful!

#### Step 3: Start Frontend (Terminal 2)

```powershell
cd d:\task
.\start-frontend.ps1
```

**Wait for:**
- ✅ "Local: http://localhost:3000"

#### Step 4: Login

1. Open browser: **http://localhost:3000**
2. Login with:
   - Email: `agent@example.com`
   - Password: `password`

**Done! ✅**

---

### 📋 Manual Method (Step by Step)

#### Step 1: Start Docker Services

**Terminal 1:**
```powershell
cd d:\task
docker-compose up --build
```

**Keep running!** Wait until you see:
- `Uvicorn running on http://0.0.0.0:8000`

#### Step 2: Initialize Database

**Terminal 2 (NEW):**
```powershell
cd d:\task
docker-compose exec api python init_db.py
```

**Expected output:**
```
✅ Database initialized successfully!
```

#### Step 3: Verify Backend

Open browser: **http://localhost:8000/docs**

Should see Swagger UI ✅

#### Step 4: Setup Frontend

**Terminal 3 (NEW):**
```powershell
cd d:\task\frontend

# Create .env.local file
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local

# Install dependencies (if not done)
npm install

# Start frontend
npm run dev
```

#### Step 5: Test Login

1. Open: **http://localhost:3000**
2. Login: `agent@example.com` / `password`
3. Should redirect to dashboard ✅

---

## 🔍 Troubleshooting "Failed to Fetch"

### Check 1: Backend Running?
```powershell
# Open: http://localhost:8000/docs
# If Swagger UI loads → Backend OK ✅
# If error → Backend not running ❌
```

### Check 2: Database Initialized?
```powershell
docker-compose exec api python init_db.py
# Should say "Database initialized successfully!"
```

### Check 3: Frontend .env.local?
```powershell
cd d:\task\frontend
type .env.local
# Should show: NEXT_PUBLIC_API_BASE=http://localhost:8000
```

### Check 4: Restart Frontend After .env.local
```powershell
# Stop frontend (Ctrl+C)
# Restart:
npm run dev
```

### Check 5: Browser Console
1. Open browser DevTools (F12)
2. Go to Network tab
3. Try login
4. Check if request to `http://localhost:8000/api/token` appears
5. Check response (should be 200 OK)

---

## ✅ Success Checklist

Before testing login:

- [ ] Docker Desktop is running
- [ ] Backend running (`docker-compose up` in Terminal 1)
- [ ] Database initialized (`init_db.py` completed)
- [ ] Backend accessible at http://localhost:8000/docs
- [ ] Frontend .env.local exists with correct URL
- [ ] Frontend running (`npm run dev` in Terminal 3)
- [ ] Browser shows login page (not error)

---

## 🎯 Expected Behavior

**When working correctly:**

1. **Login Page** loads at http://localhost:3000
2. **Enter credentials:**
   - Email: `agent@example.com`
   - Password: `password`
3. **Click "Sign In"**
4. **Redirects to Dashboard** ✅
5. **Dashboard shows:**
   - Metrics cards
   - Recent calls
   - Quick actions

**If "Failed to fetch":**
- Follow troubleshooting steps above
- Check all 3 terminals are running
- Verify backend is accessible

---

## 📞 Still Not Working?

1. **Check all services:**
   ```powershell
   docker-compose ps
   ```
   All should show "Up"

2. **Check backend logs:**
   ```powershell
   docker-compose logs api
   ```
   Look for errors

3. **Test backend directly:**
   ```powershell
   .\test-backend.ps1
   ```

4. **Reset everything:**
   ```powershell
   docker-compose down -v
   docker-compose up --build
   docker-compose exec api python init_db.py
   ```

---

## 🎉 You're Done!

Once login works:
- ✅ Backend connected
- ✅ Database working
- ✅ Frontend connected
- ✅ Full project operational!

Now you can:
- Upload calls
- View dashboards
- Check call results
- Use all features!
