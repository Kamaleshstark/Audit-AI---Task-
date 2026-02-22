# How to Run the Backend (Fix "Cannot connect to backend")

You can run the backend **without Docker** so login works from the frontend.

---

## Option A: Run backend without Docker (recommended)

### 1. Open a terminal in VSCode

Press `` Ctrl + ` `` to open the terminal.

### 2. Go to backend folder and install dependencies

```powershell
cd d:\task\backend
pip install -r requirements.txt
```

### 3. Create the database and demo users

```powershell
python init_db.py
```

You should see: `✅ Database initialized successfully!`

### 4. Start the backend server

```powershell
python run_backend.py
```

You should see something like:

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**Leave this terminal open.** The backend is now running.

### 5. Check backend in browser

Open: **http://localhost:8000/docs**

You should see the Swagger API docs.

### 6. Run the frontend (in a second terminal)

Open a **new terminal** (click `+` in the terminal panel):

```powershell
cd d:\task\frontend
echo NEXT_PUBLIC_API_BASE=http://localhost:8000 > .env.local
npm run dev
```

### 7. Login

1. Open: **http://localhost:3000**
2. Email: `agent@example.com`
3. Password: `password`
4. Click **Sign In**

Login should work now.

---

## Option B: Run backend with Docker

If you prefer Docker:

### 1. Start backend (Terminal 1)

```powershell
cd d:\task
docker-compose up --build
```

Wait for: `Uvicorn running on http://0.0.0.0:8000`

### 2. Initialize database (Terminal 2)

```powershell
cd d:\task
docker-compose exec api python init_db.py
```

### 3. Frontend and login

Same as in Option A (step 6 and 7). Use **http://localhost:8000** as backend.

---

## Summary

| Step | Command |
|------|--------|
| 1 | `cd d:\task\backend` |
| 2 | `pip install -r requirements.txt` |
| 3 | `python init_db.py` |
| 4 | `python run_backend.py` |
| 5 | Open http://localhost:8000/docs to verify |
| 6 | In another terminal: `cd d:\task\frontend` then `npm run dev` |
| 7 | Login at http://localhost:3000 with `agent@example.com` / `password` |

Backend runs on **http://localhost:8000**. As long as you see "Uvicorn running" and http://localhost:8000/docs loads, the "Cannot connect to backend" error should be resolved.
