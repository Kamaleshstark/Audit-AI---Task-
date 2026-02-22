# 🎯 START HERE - Complete Working Setup

## The Problem: "Failed to Fetch" Error

This happens when the frontend can't connect to the backend. Follow these steps to fix it.

---

## ⚡ Quick Fix (3 Steps)

### Step 1: Start Backend
```powershell
cd d:\task
.\start-backend.ps1
```
**Wait for:** "Backend Setup Complete!"

### Step 2: Start Frontend  
```powershell
cd d:\task
.\start-frontend.ps1
```
**Wait for:** "Local: http://localhost:3000"

### Step 3: Login
1. Open: **http://localhost:3000**
2. Email: `agent@example.com`
3. Password: `password`
4. Click "Sign In"

**Done! ✅**

---

## 📋 Detailed Steps (If Quick Fix Doesn't Work)

### Prerequisites Check
- [ ] Docker Desktop is **running** (check system tray)
- [ ] Node.js 18+ installed (`node --version`)

### Step 1: Start Backend Services

**Open Terminal 1 in VSCode:**
```powershell
cd d:\task
docker-compose up --build
```

**✅ Success indicators:**
- `Uvicorn running on http://0.0.0.0:8000`
- `celery@... ready`
- No error messages

**Keep this terminal running!**

### Step 2: Initialize Database

**Open Terminal 2 (NEW terminal):**
```powershell
cd d:\task
docker-compose exec api python init_db.py
```

**✅ Expected output:**
```
Created user: agent@example.com (Agent)
Created user: manager@example.com (Manager)
Created user: cxo@example.com (CXO)
Created user: admin@example.com (Admin)
Created template: Sales - Cold Call
Created template: Support - General Inquiry
Created template: Collections - Payment Reminder
✅ Database initialized successfully!
```

### Step 3: Verify Backend is Working

**Open browser:** http://localhost:8000/docs

**✅ Should see:**
- Swagger UI documentation
- List of API endpoints

**If you see this → Backend is working! ✅**

### Step 4: Setup Frontend Environment

**Open Terminal 3 (NEW terminal):**
```powershell
cd d:\task\frontend

# Create environment file
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local

# Verify it was created
type .env.local
```

**✅ Should show:** `NEXT_PUBLIC_API_BASE=http://localhost:8000`

### Step 5: Install Frontend Dependencies (if needed)

```powershell
cd d:\task\frontend
npm install
```

**Wait for completion** (~2 minutes)

### Step 6: Start Frontend

```powershell
npm run dev
```

**✅ Success indicators:**
```
  ▲ Next.js 14.2.7
  - Local:        http://localhost:3000
```

### Step 7: Test Login

1. **Open browser:** http://localhost:3000
2. **Should redirect to:** `/login` page
3. **Enter credentials:**
   - Email: `agent@example.com`
   - Password: `password`
4. **Click "Sign In"**

**✅ Should redirect to dashboard!**

---

## 🔍 Troubleshooting

### Issue: Still Getting "Failed to Fetch"

**Check 1: Backend Running?**
```powershell
# Open: http://localhost:8000/docs
# If Swagger UI loads → Backend OK ✅
```

**Check 2: Database Initialized?**
```powershell
docker-compose exec api python init_db.py
# Should say "Database initialized successfully!"
```

**Check 3: Frontend .env.local Exists?**
```powershell
cd d:\task\frontend
type .env.local
# Should show: NEXT_PUBLIC_API_BASE=http://localhost:8000
```

**Check 4: Restart Frontend After Creating .env.local**
```powershell
# Stop frontend (Ctrl+C)
# Restart:
npm run dev
```

**Check 5: Browser Console (F12)**
- Open DevTools → Network tab
- Try login
- Check if request to `http://localhost:8000/api/token` appears
- Check response status (should be 200)

### Issue: Docker Containers Won't Start

```powershell
# Stop everything
docker-compose down

# Remove volumes (clean slate)
docker-compose down -v

# Start again
docker-compose up --build
```

### Issue: Port Already in Use

```powershell
# Check what's using port 8000
netstat -ano | findstr :8000

# Stop Docker containers
docker-compose down

# Or change port in docker-compose.yml
```

---

## ✅ Verification Checklist

Before testing login, verify:

- [ ] **Docker Desktop is running** (check system tray)
- [ ] **Backend running** (Terminal 1 shows "Uvicorn running")
- [ ] **Database initialized** (Terminal 2 shows "✅ Database initialized")
- [ ] **Backend accessible** (http://localhost:8000/docs loads)
- [ ] **Frontend .env.local exists** (with correct API URL)
- [ ] **Frontend running** (Terminal 3 shows "Local: http://localhost:3000")
- [ ] **Browser shows login page** (not error page)

---

## 🎯 Expected Flow

**When everything works:**

1. **Open http://localhost:3000**
   - Redirects to `/login` ✅

2. **Login page appears**
   - Email field ✅
   - Password field ✅
   - Sign In button ✅

3. **Enter credentials**
   - Email: `agent@example.com`
   - Password: `password`

4. **Click "Sign In"**
   - No "Failed to fetch" error ✅
   - Redirects to `/dashboard` ✅

5. **Dashboard appears**
   - Metrics cards ✅
   - Recent calls ✅
   - Quick actions ✅

---

## 📞 Still Having Issues?

1. **Test backend directly:**
   ```powershell
   cd d:\task
   .\test-backend.ps1
   ```
   Should show: ✅ Health check: ok, ✅ Login test successful!

2. **Check all services:**
   ```powershell
   docker-compose ps
   ```
   All should show "Up"

3. **View backend logs:**
   ```powershell
   docker-compose logs api
   ```
   Look for errors

4. **Complete reset:**
   ```powershell
   docker-compose down -v
   docker-compose up --build
   docker-compose exec api python init_db.py
   ```

---

## 🎉 Success!

Once login works:
- ✅ Backend connected
- ✅ Database working  
- ✅ Frontend connected
- ✅ **Full project operational!**

Now you can:
- Upload call recordings
- View dashboards
- Check call results
- Use all features!

---

## 📚 Additional Resources

- **Detailed Setup:** See `SETUP-COMPLETE.md`
- **Quick Reference:** See `QUICK-START.md`
- **Troubleshooting:** See `SETUP-COMPLETE.md` troubleshooting section

---

**Need help? Check the troubleshooting section above or review the detailed guides!**
