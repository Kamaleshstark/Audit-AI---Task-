# 📘 Terminal 1: Start Backend - Complete Step-by-Step Guide

## What is Terminal 1?
Terminal 1 is where you start the **backend server** (the API that handles login, database, file uploads, etc.)

---

## 🎯 Step-by-Step Instructions

### Step 1: Open VSCode Terminal

**Method 1: Keyboard Shortcut**
- Press: `` Ctrl + ` `` (Control + backtick key)
- The backtick key (`) is usually above the Tab key, next to the number 1

**Method 2: Menu**
- Click `Terminal` in the top menu
- Click `New Terminal`

**Method 3: View Menu**
- Click `View` in the top menu
- Click `Terminal`

**✅ Result:** You'll see a terminal panel at the bottom of VSCode

---

### Step 2: Check Your Current Location

**In the terminal, you'll see something like:**
```
PS C:\Users\YourName>
```
or
```
PS D:\some\folder>
```

**This shows where you are in your computer's folders.**

---

### Step 3: Navigate to Project Folder

**Type this command:**
```powershell
cd d:\task
```

**Press Enter**

**What this does:**
- `cd` = "change directory" (go to a folder)
- `d:\task` = your project folder location
- This command moves you into your project folder

**✅ After pressing Enter, you should see:**
```
PS D:\task>
```

**This means you're now in the correct folder!**

---

### Step 4: Start Backend Services

**Type this command:**
```powershell
docker-compose up --build
```

**Press Enter**

**What this does:**
- `docker-compose` = tool that runs multiple services together
- `up` = start all services
- `--build` = rebuild Docker images if needed

**This command will:**
1. Build Docker images (if needed)
2. Start PostgreSQL database
3. Start Redis (for job queue)
4. Start MinIO (for file storage)
5. Start FastAPI backend server
6. Start Celery worker (for processing)

---

### Step 5: Wait for Services to Start

**You'll see lots of output scrolling. This is normal!**

**Look for these messages:**

**✅ Good signs:**
```
postgres_1  | database system is ready to accept connections
redis_1     | Ready to accept connections
minio_1     | API: http://0.0.0.0:9000
api_1       | Uvicorn running on http://0.0.0.0:8000
worker_1    | celery@... ready
```

**⏳ This takes 1-3 minutes on first run**

---

### Step 6: Keep Terminal Running

**⚠️ IMPORTANT:** 
- **DO NOT close this terminal!**
- **DO NOT press Ctrl+C!**
- **DO NOT stop the command!**

**The terminal should keep showing logs like:**
```
api_1       | INFO:     Application startup complete.
api_1       | INFO:     Uvicorn running on http://0.0.0.0:8000
```

**This means your backend is running! ✅**

---

## 📊 What You Should See

### When Everything Works:

```
PS D:\task> docker-compose up --build
[+] Building 0.0s (0/0) finished
[+] Running 5/5
 ✔ Container auditai_postgres   Started
 ✔ Container auditai_redis      Started  
 ✔ Container auditai_minio       Started
 ✔ Container auditai_api         Started
 ✔ Container auditai_worker      Started

auditai_postgres | 2026-02-20 ... database system is ready to accept connections
auditai_redis     | * Ready to accept connections
auditai_minio     | API: http://0.0.0.0:9000
auditai_api       | INFO:     Started server process
auditai_api       | INFO:     Waiting for application startup.
auditai_api       | INFO:     Application startup complete.
auditai_api       | INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
auditai_worker    | celery@... ready
```

**✅ This means backend is running successfully!**

---

## 🔍 How to Verify Backend is Running

### Method 1: Check Terminal Output
Look for this line:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```
**If you see this → Backend is running! ✅**

### Method 2: Open Browser
1. Open your web browser
2. Go to: **http://localhost:8000/docs**
3. **If you see Swagger UI (API documentation page) → Backend is working! ✅**

### Method 3: Check Docker Containers
Open a **NEW terminal** and type:
```powershell
docker ps
```
**You should see 5 containers running:**
- auditai_postgres
- auditai_redis
- auditai_minio
- auditai_api
- auditai_worker

---

## ❌ Common Problems

### Problem 1: "docker-compose: command not found"

**Solution:**
- Docker Desktop is not installed or not running
- **Fix:** Install Docker Desktop and make sure it's running

### Problem 2: "Cannot connect to Docker daemon"

**Solution:**
- Docker Desktop is not running
- **Fix:** 
  1. Open Docker Desktop application
  2. Wait until it says "Docker Desktop is running"
  3. Try the command again

### Problem 3: Port 8000 already in use

**Solution:**
- Something else is using port 8000
- **Fix:**
  ```powershell
  # Stop everything
  docker-compose down
  
  # Find what's using port 8000
  netstat -ano | findstr :8000
  
  # Stop that process or change port in docker-compose.yml
  ```

### Problem 4: "No such file or directory"

**Solution:**
- You're not in the correct folder
- **Fix:**
  ```powershell
  # Check where you are
  pwd
  
  # Go to project folder
  cd d:\task
  
  # Verify you're in the right place
  dir
  # Should see: docker-compose.yml, backend, frontend folders
  ```

### Problem 5: Services keep restarting

**Solution:**
- There's an error in the configuration
- **Fix:**
  ```powershell
  # Stop everything
  docker-compose down
  
  # Check logs
  docker-compose logs api
  
  # Restart
  docker-compose up --build
  ```

---

## 🛑 How to Stop Backend

**When you want to stop the backend:**

1. **Go to Terminal 1** (where backend is running)
2. **Press:** `Ctrl + C`
3. **Wait** for containers to stop
4. **Or type:** `docker-compose down`

**You'll see:**
```
Gracefully stopping... (press Ctrl+C again to force)
[+] Running 0/5
 ✔ Container auditai_worker      Stopped
 ✔ Container auditai_api         Stopped
 ✔ Container auditai_minio       Stopped
 ✔ Container auditai_redis       Stopped
 ✔ Container auditai_postgres    Stopped
```

**✅ Backend is now stopped**

---

## 📝 Quick Reference

### Start Backend:
```powershell
cd d:\task
docker-compose up --build
```

### Stop Backend:
```powershell
# In Terminal 1, press Ctrl+C
# Or in new terminal:
cd d:\task
docker-compose down
```

### Check Status:
```powershell
docker-compose ps
```

### View Logs:
```powershell
docker-compose logs api
```

---

## ✅ Success Checklist

Before moving to Terminal 2, make sure:

- [ ] Terminal 1 shows "Uvicorn running on http://0.0.0.0:8000"
- [ ] No error messages in red
- [ ] All 5 containers are running
- [ ] http://localhost:8000/docs opens in browser
- [ ] Terminal is still running (not stopped)

---

## 🎯 Next Steps

Once Terminal 1 is running successfully:

1. **Open Terminal 2** (new terminal)
2. **Initialize database** (see Terminal 2 guide)
3. **Open Terminal 3** (another new terminal)
4. **Start frontend** (see Terminal 3 guide)

---

## 💡 Pro Tips

1. **Keep Terminal 1 visible** - You can see if backend has errors
2. **Don't close Terminal 1** - Backend needs to keep running
3. **Check logs regularly** - They show what's happening
4. **Use split terminal** - Right-click terminal tab → "Split Terminal" to see multiple terminals

---

## 🆘 Still Having Issues?

1. **Check Docker Desktop is running** (system tray icon)
2. **Restart Docker Desktop** if needed
3. **Check you're in correct folder:** `cd d:\task`
4. **Verify docker-compose.yml exists:** `dir docker-compose.yml`
5. **Try restarting:** `docker-compose down` then `docker-compose up --build`

---

**Once Terminal 1 shows "Uvicorn running" → Backend is ready! ✅**

**Move to Terminal 2 to initialize the database!**
