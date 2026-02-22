# Start Audit AI — Step by Step

Run these commands **in order** in your VSCode terminal.

---

## Terminal 1 — Backend

### 1. Go to backend folder
```powershell
cd d:\task\backend
```

### 2. Install all dependencies
```powershell
pip install -r requirements.txt
```

### 3. Create database and demo users
```powershell
python init_db.py
```
You should see: `✅  Database ready!`

### 4. Start backend server
```powershell
python run_backend.py
```
You should see: `INFO:     Uvicorn running on http://0.0.0.0:8000`

**Keep this terminal open.**

### 5. Verify backend
Open browser: **http://localhost:8000/docs** — Swagger page should load.

---

## Terminal 2 — Frontend

Click **`+`** to open a new terminal.

### 1. Go to frontend folder
```powershell
cd d:\task\frontend
```

### 2. Create env file (API URL)
```powershell
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local
```

### 3. Install dependencies
```powershell
npm install
```

### 4. Start frontend
```powershell
npm run dev
```
You should see: `Local: http://localhost:3000`

---

## Login

1. Open: **http://localhost:3000**
2. Email: `agent@example.com`
3. Password: `password`
4. Click **Sign In** → Dashboard

---

## If Backend Fails

**Install missing module:**
```powershell
pip install email-validator
```

**Then restart backend:**
```powershell
python run_backend.py
```
