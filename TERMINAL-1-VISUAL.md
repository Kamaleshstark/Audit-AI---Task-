# 🎬 Visual Guide: Terminal 1 - Start Backend

## What You'll See - Visual Walkthrough

---

## Step 1: Opening Terminal

**Before:**
```
[VSCode Window]
├── File Explorer (left)
├── Code Editor (center)
└── [No terminal visible]
```

**After pressing `` Ctrl + ` ``:**
```
[VSCode Window]
├── File Explorer (left)
├── Code Editor (center)
└── Terminal (bottom)
    └── PS C:\Users\YourName>
```

**✅ Terminal is now open at the bottom!**

---

## Step 2: Navigating to Project Folder

**Type:** `cd d:\task`

**Before:**
```
PS C:\Users\YourName>
```

**After pressing Enter:**
```
PS D:\task>
```

**✅ You're now in the project folder!**

---

## Step 3: Starting Backend

**Type:** `docker-compose up --build`

**What happens:**
```
PS D:\task> docker-compose up --build

[+] Building...
[+] Running 5/5
 ✔ Container auditai_postgres   Started
 ✔ Container auditai_redis      Started
 ✔ Container auditai_minio       Started
 ✔ Container auditai_api         Started
 ✔ Container auditai_worker      Started
```

**✅ Containers are starting!**

---

## Step 4: Services Starting Up

**You'll see logs scrolling:**

```
auditai_postgres | 2026-02-20 10:00:00.000 UTC [1] LOG:  database system is ready
auditai_redis    | * Ready to accept connections
auditai_minio    | API: http://0.0.0.0:9000
auditai_api      | INFO:     Started server process [1]
auditai_api      | INFO:     Waiting for application startup.
auditai_api      | INFO:     Application startup complete.
auditai_api      | INFO:     Uvicorn running on http://0.0.0.0:8000
auditai_worker   | celery@abc123 ready
```

**✅ All services are running!**

---

## Step 5: Backend Running (Success!)

**Final state - Terminal 1:**

```
PS D:\task> docker-compose up --build
[+] Running 5/5
 ✔ Container auditai_postgres   Started
 ✔ Container auditai_redis      Started
 ✔ Container auditai_minio      Started
 ✔ Container auditai_api        Started
 ✔ Container auditai_worker     Started

auditai_postgres | database system is ready to accept connections
auditai_redis    | Ready to accept connections
auditai_minio    | API: http://0.0.0.0:9000
auditai_api      | INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
auditai_worker   | celery@... ready

[Logs continue scrolling...]
```

**✅ Backend is running! Keep this terminal open!**

---

## 🎯 Key Indicators of Success

### ✅ Good Signs:
- `Uvicorn running on http://0.0.0.0:8000` ← **MOST IMPORTANT!**
- `database system is ready`
- `Ready to accept connections`
- `celery@... ready`
- No red error messages
- Logs keep scrolling

### ❌ Bad Signs:
- Red error messages
- `ERROR:` in logs
- Containers keep restarting
- `Cannot connect to Docker`
- Port already in use errors

---

## 📸 Screenshot Reference

**Your Terminal 1 should look like this:**

```
┌─────────────────────────────────────────────────────────┐
│ Terminal 1: Backend                                     │
├─────────────────────────────────────────────────────────┤
│ PS D:\task> docker-compose up --build                  │
│                                                         │
│ [+] Building 0.0s (0/0) finished                       │
│ [+] Running 5/5                                         │
│  ✔ Container auditai_postgres   Started                │
│  ✔ Container auditai_redis      Started                │
│  ✔ Container auditai_minio      Started                │
│  ✔ Container auditai_api        Started                │
│  ✔ Container auditai_worker     Started                │
│                                                         │
│ auditai_postgres | database system is ready            │
│ auditai_redis    | Ready to accept connections         │
│ auditai_minio    | API: http://0.0.0.0:9000            │
│ auditai_api      | INFO: Uvicorn running on            │
│                  |      http://0.0.0.0:8000            │
│ auditai_worker   | celery@... ready                   │
│                                                         │
│ [Logs continue...]                                     │
└─────────────────────────────────────────────────────────┘
```

**✅ This is what success looks like!**

---

## 🎓 Beginner-Friendly Explanation

### What is "Backend"?
- **Backend** = The server that handles:
  - User login
  - Database operations
  - File uploads
  - Processing calls
  - API requests

### What is Docker Compose?
- **Docker Compose** = Tool that runs multiple services together
- Like starting 5 programs at once:
  1. Database (PostgreSQL)
  2. Cache (Redis)
  3. File Storage (MinIO)
  4. API Server (FastAPI)
  5. Worker (Celery)

### Why Keep Terminal Running?
- Backend needs to **keep running** to handle requests
- If you close it, backend stops working
- Like keeping a restaurant open - it needs to stay open to serve customers

---

## ✅ Checklist: Is Backend Running?

Before moving to Terminal 2, check:

- [ ] Terminal shows `Uvicorn running on http://0.0.0.0:8000`
- [ ] No red error messages
- [ ] Can open http://localhost:8000/docs in browser
- [ ] Terminal is still running (not stopped)
- [ ] Logs are scrolling (shows activity)

**If all checked → Backend is ready! ✅**

---

**Next: Open Terminal 2 to initialize the database!**
