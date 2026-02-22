# 🚀 Complete Setup Guide - Fix "Failed to Fetch" Error

## The Problem
"Failed to fetch" means the frontend cannot connect to the backend API. This happens when:
1. Backend is not running
2. Database is not initialized
3. Environment variables are missing
4. Services are not started properly

## ✅ Complete Solution - Step by Step

### Step 1: Check Prerequisites

**Make sure Docker Desktop is running!**
- Open Docker Desktop
- Wait until it shows "Docker Desktop is running"

### Step 2: Start Backend Services

Open **Terminal 1** in VSCode:

```powershell
cd d:\task
docker-compose up --build
```

**Wait for these messages:**
- ✅ `Uvicorn running on http://0.0.0.0:8000`
- ✅ `celery@... ready`
- ✅ Database connection successful

**Keep this terminal running!**

### Step 3: Initialize Database (Wait 10 seconds after Step 2)

Open **Terminal 2** in VSCode (NEW terminal):

```powershell
cd d:\task
docker-compose exec api python init_db.py
```

**Expected output:**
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

### Step 4: Verify Backend is Running

Open browser and go to: **http://localhost:8000/docs**

You should see:
- ✅ Swagger UI documentation
- ✅ API endpoints listed

**If you see this, backend is working!**

### Step 5: Setup Frontend Environment

Open **Terminal 3** in VSCode (NEW terminal):

```powershell
cd d:\task\frontend

# Create .env.local file
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local

# Verify it was created
type .env.local
```

You should see: `NEXT_PUBLIC_API_BASE=http://localhost:8000`

### Step 6: Install Frontend Dependencies (if not done)

```powershell
cd d:\task\frontend
npm install
```

### Step 7: Start Frontend

```powershell
npm run dev
```

**Wait for:**
```
  ▲ Next.js 14.2.7
  - Local:        http://localhost:3000
```

### Step 8: Test Login

1. Open browser: **http://localhost:3000**
2. You should be redirected to login page
3. Use credentials:
   - Email: `agent@example.com`
   - Password: `password`
4. Click "Sign In"

**If login works, you're done! ✅**

---

## 🔧 Troubleshooting

### Issue: "Failed to fetch" still appears

**Check 1: Is backend running?**
```powershell
# In Terminal 1, you should see logs
# If not, restart:
docker-compose down
docker-compose up --build
```

**Check 2: Can you access backend directly?**
Open browser: http://localhost:8000/docs
- ✅ If Swagger UI loads → Backend is working
- ❌ If error → Backend is not running

**Check 3: Is database initialized?**
```powershell
docker-compose exec api python init_db.py
```
If it says "already exists", that's OK.

**Check 4: Is .env.local file correct?**
```powershell
cd d:\task\frontend
type .env.local
```
Should show: `NEXT_PUBLIC_API_BASE=http://localhost:8000`

**Check 5: Restart frontend after creating .env.local**
```powershell
# Stop frontend (Ctrl+C)
# Then restart:
npm run dev
```

### Issue: Docker containers won't start

```powershell
# Stop everything
docker-compose down

# Remove volumes (clean slate)
docker-compose down -v

# Start again
docker-compose up --build
```

### Issue: Port 8000 already in use

```powershell
# Find what's using port 8000
netstat -ano | findstr :8000

# Stop Docker containers
docker-compose down

# Change port in docker-compose.yml (if needed)
# Or stop the other service using port 8000
```

### Issue: Database connection error

```powershell
# Check if Postgres is running
docker-compose ps

# Check Postgres logs
docker-compose logs postgres

# Restart Postgres
docker-compose restart postgres
```

---

## ✅ Quick Verification Checklist

Before testing login, verify:

- [ ] Docker Desktop is running
- [ ] Backend is running (Terminal 1 shows "Uvicorn running")
- [ ] Database initialized (Terminal 2 shows "✅ Database initialized")
- [ ] Backend accessible at http://localhost:8000/docs
- [ ] Frontend .env.local exists with correct API URL
- [ ] Frontend is running (Terminal 3 shows "Local: http://localhost:3000")
- [ ] Browser console shows no CORS errors

---

## 🎯 Expected Flow After Setup

1. **Open http://localhost:3000**
   - Should redirect to `/login`

2. **Login page appears**
   - Email field
   - Password field
   - Sign In button

3. **Enter credentials:**
   - Email: `agent@example.com`
   - Password: `password`

4. **Click Sign In**
   - Should redirect to `/dashboard`
   - Should show dashboard with metrics

5. **If "Failed to fetch":**
   - Follow troubleshooting steps above
   - Check browser console (F12) for errors
   - Check backend logs in Terminal 1

---

## 📞 Still Having Issues?

1. **Check all 3 terminals are running:**
   - Terminal 1: `docker-compose up` (backend)
   - Terminal 2: Database initialized
   - Terminal 3: `npm run dev` (frontend)

2. **Check browser console (F12):**
   - Look for network errors
   - Check if API calls are being made
   - Verify request URL is `http://localhost:8000/api/token`

3. **Test backend directly:**
   ```powershell
   # Test login endpoint
   curl -X POST "http://localhost:8000/api/token" `
     -H "Content-Type: application/x-www-form-urlencoded" `
     -d "username=agent@example.com&password=password"
   ```
   Should return JSON with `access_token`

4. **Check Docker containers:**
   ```powershell
   docker-compose ps
   ```
   All should show "Up" status

---

## 🎉 Success Indicators

When everything works:
- ✅ Login page loads
- ✅ Login succeeds (no "Failed to fetch")
- ✅ Redirects to dashboard
- ✅ Dashboard shows metrics
- ✅ No errors in browser console
- ✅ No errors in backend logs
