# 🚀 Step-by-Step: Run Frontend & Backend in VSCode

## Complete Guide with Exact Commands

---

## 📋 Prerequisites

Before starting, make sure:
- ✅ Docker Desktop is **running** (check system tray)
- ✅ VSCode is open with project folder (`d:\task`)

---

## 🎯 Step-by-Step Commands

### Step 1: Open VSCode Terminal

**Press:** `` Ctrl + ` `` (backtick key) or go to `Terminal → New Terminal`

You'll see a terminal at the bottom of VSCode.

---

### Step 2: Start Backend Services (Terminal 1)

**In the terminal, type these commands one by one:**

```powershell
cd d:\task
```

**Press Enter**

```powershell
docker-compose up --build
```

**Press Enter**

**✅ What you should see:**
- Docker building images
- Services starting (postgres, redis, minio, api, worker)
- Eventually: `Uvicorn running on http://0.0.0.0:8000`
- `celery@... ready`

**⚠️ IMPORTANT:** Keep this terminal running! Don't close it!

---

### Step 3: Open a NEW Terminal for Database Setup

**Click the `+` button** next to the terminal tab (or press `` Ctrl + Shift + ` ``)

**In the NEW terminal, type:**

```powershell
cd d:\task
```

**Press Enter**

```powershell
docker-compose exec api python init_db.py
```

**Press Enter**

**✅ What you should see:**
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

**✅ Done!** You can close this terminal or keep it open.

---

### Step 4: Verify Backend is Running

**Open your web browser** and go to:

```
http://localhost:8000/docs
```

**✅ You should see:**
- Swagger UI documentation page
- List of API endpoints

**If you see this → Backend is working! ✅**

---

### Step 5: Setup Frontend Environment

**Open a NEW Terminal** (click `+` or `` Ctrl + Shift + ` ``)

**Type these commands:**

```powershell
cd d:\task\frontend
```

**Press Enter**

```powershell
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local
```

**Press Enter**

```powershell
type .env.local
```

**Press Enter**

**✅ Should show:** `NEXT_PUBLIC_API_BASE=http://localhost:8000`

---

### Step 6: Install Frontend Dependencies (First Time Only)

**In the same terminal (frontend folder), type:**

```powershell
npm install
```

**Press Enter**

**⏳ Wait for completion** (~2-3 minutes on first run)

**✅ When done, you'll see:**
- List of installed packages
- No errors

**Note:** Skip this step if you've already run `npm install` before.

---

### Step 7: Start Frontend Development Server

**In the same terminal (still in frontend folder), type:**

```powershell
npm run dev
```

**Press Enter**

**✅ What you should see:**
```
  ▲ Next.js 14.2.7
  - Local:        http://localhost:3000

  ○ Compiling / ...
  ✓ Compiled in 2.5s
```

**✅ Frontend is now running!**

**⚠️ IMPORTANT:** Keep this terminal running too!

---

### Step 8: Open Application in Browser

**Open your web browser** and go to:

```
http://localhost:3000
```

**✅ You should see:**
- Login page
- Email field
- Password field
- Sign In button

---

### Step 9: Test Login

**On the login page:**

1. **Email field:** Type `agent@example.com`
2. **Password field:** Type `password`
3. **Click:** "Sign In" button

**✅ Success indicators:**
- No "Failed to fetch" error
- Redirects to dashboard
- Dashboard shows metrics and calls

---

## 📊 Summary: What Should Be Running

You should have **2 terminals running**:

### Terminal 1 (Backend):
```
d:\task> docker-compose up --build
```
- Shows Docker logs
- Shows "Uvicorn running on http://0.0.0.0:8000"
- **Keep running!**

### Terminal 2 (Frontend):
```
d:\task\frontend> npm run dev
```
- Shows Next.js dev server
- Shows "Local: http://localhost:3000"
- **Keep running!**

---

## 🛑 How to Stop Everything

### Stop Frontend:
- Go to Terminal 2 (frontend)
- Press `Ctrl + C`
- Type `Y` and press Enter

### Stop Backend:
- Go to Terminal 1 (backend)
- Press `Ctrl + C`
- Wait for containers to stop
- Or type: `docker-compose down`

---

## 🔄 Quick Restart Commands

### Restart Backend Only:
```powershell
# In Terminal 1
Ctrl + C  (stop)
docker-compose up --build  (start again)
```

### Restart Frontend Only:
```powershell
# In Terminal 2
Ctrl + C  (stop)
npm run dev  (start again)
```

### Restart Everything:
```powershell
# Stop all
docker-compose down

# Start backend
docker-compose up --build

# In new terminal - init database
docker-compose exec api python init_db.py

# In new terminal - start frontend
cd d:\task\frontend
npm run dev
```

---

## ✅ Verification Checklist

Before testing login, make sure:

- [ ] **Terminal 1:** Shows "Uvicorn running" (backend)
- [ ] **Terminal 2:** Shows "Local: http://localhost:3000" (frontend)
- [ ] **Browser:** http://localhost:8000/docs shows Swagger UI
- [ ] **Browser:** http://localhost:3000 shows login page
- [ ] **File exists:** `d:\task\frontend\.env.local` with correct API URL

---

## 🐛 Troubleshooting

### Problem: "Failed to fetch" on login

**Solution:**
1. Check Terminal 1 shows backend is running
2. Open http://localhost:8000/docs in browser
3. If Swagger UI doesn't load → Backend not running
4. Restart backend: `docker-compose up --build`

### Problem: Frontend shows error

**Solution:**
1. Check Terminal 2 shows frontend is running
2. Verify `.env.local` exists: `type .env.local`
3. Restart frontend: `Ctrl + C`, then `npm run dev`

### Problem: Port already in use

**Solution:**
```powershell
# Stop everything
docker-compose down

# Check what's using port
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# Start again
docker-compose up --build
```

### Problem: Database errors

**Solution:**
```powershell
# Re-initialize database
docker-compose exec api python init_db.py
```

---

## 📝 Quick Reference Commands

### Backend Commands:
```powershell
# Start backend
cd d:\task
docker-compose up --build

# Initialize database
docker-compose exec api python init_db.py

# Stop backend
docker-compose down

# View logs
docker-compose logs api
```

### Frontend Commands:
```powershell
# Navigate to frontend
cd d:\task\frontend

# Create environment file
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local

# Install dependencies (first time)
npm install

# Start frontend
npm run dev

# Stop frontend
Ctrl + C
```

---

## 🎉 Success!

When everything works:
- ✅ Backend running on http://localhost:8000
- ✅ Frontend running on http://localhost:3000
- ✅ Login works (no errors)
- ✅ Dashboard loads

**You're all set! 🚀**

---

## 💡 Pro Tips

1. **Use VSCode's split terminal** - Right-click terminal tab → "Split Terminal"
2. **Save terminal sessions** - VSCode remembers your terminals
3. **Use terminal tabs** - Click `+` to open multiple terminals
4. **Check logs** - Always check terminal output for errors

---

**Need help? Check the troubleshooting section above!**
