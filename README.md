# Audit AI - Call Quality Assurance Platform

Enterprise-grade speech intelligence platform for automating call QA and compliance audits.

## 🚀 Quick Start Guide (VSCode Local Setup)

### Prerequisites

Before starting, ensure you have installed:

1. **Docker Desktop** - [Download here](https://www.docker.com/products/docker-desktop/)
   - Make sure Docker Desktop is running before proceeding
2. **Node.js 18+** - [Download here](https://nodejs.org/)
   - Includes `npm` package manager
3. **VSCode** - Your current IDE

### Step-by-Step Setup Instructions

#### Step 1: Open Project in VSCode

1. Open VSCode
2. Click `File → Open Folder...`
3. Navigate to `d:\task` and select it
4. You should see the project structure in the Explorer sidebar

#### Step 2: Start Backend Services (Docker Compose)

1. Open a terminal in VSCode:
   - Press `` Ctrl + ` `` (backtick) or go to `Terminal → New Terminal`
2. In the terminal, run:

```powershell
cd d:\task
docker-compose up --build
```

**What this does:**
- Builds the backend Docker image
- Starts PostgreSQL database (port 5432)
- Starts Redis (port 6379)
- Starts MinIO object storage (ports 9000, 9001)
- Starts FastAPI backend API (port 8000)
- Starts Celery worker for async processing

**Wait for:** You should see logs indicating all services are running. Look for:
- `Uvicorn running on http://0.0.0.0:8000`
- `celery@... ready`
- Database and Redis connection messages

**Keep this terminal running** - don't close it!

#### Step 3: Initialize Database (Create Default Users & Templates)

1. Open a **NEW** terminal in VSCode:
   - Click the `+` button in the terminal panel or press `` Ctrl + Shift + ` ``
2. Run the initialization script:

```powershell
cd d:\task\backend
docker-compose exec api python init_db.py
```

**OR** if running locally (without Docker):

```powershell
cd d:\task\backend
pip install -r requirements.txt
python init_db.py
```

**What this does:**
- Creates database tables
- Creates 4 default users:
  - `agent@example.com` / `password` (Agent role)
  - `manager@example.com` / `password` (Manager role)
  - `cxo@example.com` / `password` (CXO role)
  - `admin@example.com` / `password` (Admin role)
- Creates 3 default scoring templates:
  - Sales - Cold Call
  - Support - General Inquiry
  - Collections - Payment Reminder

#### Step 4: Install Frontend Dependencies

1. Open a **NEW** terminal in VSCode
2. Navigate to frontend directory and install dependencies:

```powershell
cd d:\task\frontend
npm install
```

**Wait for:** Installation to complete (may take 1-2 minutes)

#### Step 5: Configure Frontend Environment

Create a `.env.local` file in the `frontend` directory:

1. In VSCode, right-click `frontend` folder → `New File`
2. Name it `.env.local`
3. Add this content:

```env
NEXT_PUBLIC_API_BASE=http://localhost:8000
```

#### Step 6: Start Frontend Development Server

In the same terminal (where you ran `npm install`), run:

```powershell
npm run dev
```

**Wait for:** You should see:
```
  ▲ Next.js 14.2.7
  - Local:        http://localhost:3000
```

#### Step 7: Access the Application

1. Open your web browser
2. Navigate to: **http://localhost:3000**
3. You should be automatically redirected to the login page

#### Step 8: Login and Test

1. **Login Page** appears
2. Use any of these credentials:
   - Email: `agent@example.com` / Password: `password`
   - Email: `manager@example.com` / Password: `password`
   - Email: `cxo@example.com` / Password: `password`
3. After login, you'll see the **Dashboard** with:
   - Role-based view (Agent/Manager/CXO)
   - Metrics cards (Total Calls, Completed, Average Score, etc.)
   - Recent calls list
   - Quick actions (Upload Call, View All Calls)

#### Step 9: Upload a Test Call

1. Click **"Upload Call"** button or navigate to `/upload`
2. Select a **Call Type/Template** from the dropdown
3. Choose an audio file (`.wav`, `.mp3`, or `.zip`)
   - For testing, any small audio file will work
4. Click **"Upload & Queue for Processing"**
5. You'll be redirected to the call detail page
6. The call status will change from `queued` → `processing` → `completed`
7. Once completed, you'll see evaluation results with scores

---

## 📁 Project Structure

```
d:\task/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── main.py         # FastAPI app & routes
│   │   ├── models.py       # SQLAlchemy models
│   │   ├── auth.py          # JWT authentication
│   │   ├── tasks.py         # Celery async tasks
│   │   ├── storage.py       # MinIO/S3 storage
│   │   └── ...
│   ├── Dockerfile
│   ├── requirements.txt
│   └── init_db.py          # Database initialization script
│
├── frontend/                # Next.js frontend
│   ├── app/
│   │   ├── login/          # Login page
│   │   ├── dashboard/      # Role-based dashboard
│   │   ├── upload/         # File upload page
│   │   └── calls/          # Call detail pages
│   ├── lib/
│   │   └── api.ts          # API client
│   └── package.json
│
└── docker-compose.yml       # Docker orchestration
```

---

## 🔧 Troubleshooting

### Issue: Docker containers won't start

**Solution:**
- Make sure Docker Desktop is running
- Check if ports 8000, 5432, 6379, 9000 are available
- Try: `docker-compose down` then `docker-compose up --build`

### Issue: Frontend can't connect to backend

**Solution:**
- Verify backend is running: `http://localhost:8000/docs` should show Swagger UI
- Check `.env.local` file exists with `NEXT_PUBLIC_API_BASE=http://localhost:8000`
- Restart frontend dev server after creating `.env.local`

### Issue: Database initialization fails

**Solution:**
- Make sure PostgreSQL container is running: `docker-compose ps`
- Wait a few seconds after starting containers before running `init_db.py`
- Check database logs: `docker-compose logs postgres`

### Issue: npm install fails with ESLint error

**Solution:**
- The `package.json` is already fixed with ESLint 8
- Delete `node_modules` and `package-lock.json` if they exist
- Run `npm install` again

### Issue: "Unauthorized" errors

**Solution:**
- Make sure you've run `init_db.py` to create users
- Check you're using correct credentials from Step 3
- Clear browser localStorage and login again

---

## 🎯 Key Features Implemented

✅ **Authentication & Authorization**
- JWT-based login
- Role-based access control (Agent, Manager, CXO, Admin)
- Secure password hashing

✅ **File Upload & Processing**
- Single file upload (WAV, MP3)
- Bulk ZIP upload support
- Async processing via Celery
- Status tracking (queued → processing → completed)

✅ **Role-Based Dashboards**
- Agent Dashboard: Personal call metrics
- Manager Dashboard: Team-level analytics
- CXO Dashboard: Company-wide KPIs

✅ **Call Management**
- View call details
- Real-time status updates
- Evaluation results display
- Compliance flags visualization

✅ **Scoring Templates**
- Configurable call types
- JSON schema validation
- Template management (Manager+ roles)

---

## 📡 API Endpoints

The backend API is available at `http://localhost:8000`

**Interactive API Docs:** `http://localhost:8000/docs` (Swagger UI)

**Key Endpoints:**
- `POST /api/token` - Login (get JWT token)
- `POST /api/upload` - Upload call recording
- `GET /api/calls/{call_id}` - Get call details
- `GET /api/calls/{call_id}/results` - Get evaluation results
- `GET /api/dashboard/metrics` - Get dashboard metrics
- `GET /api/templates` - List scoring templates

---

## 🛠️ Development Commands

### Backend (Docker)

```powershell
# Start all services
docker-compose up --build

# View logs
docker-compose logs -f api
docker-compose logs -f worker

# Stop services
docker-compose down

# Rebuild after code changes
docker-compose up --build --force-recreate
```

### Frontend

```powershell
cd frontend

# Development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Lint code
npm run lint
```

### Database

```powershell
# Initialize/reset database
cd backend
python init_db.py

# Access PostgreSQL (if needed)
docker-compose exec postgres psql -U auditai -d auditai
```

---

## 📝 Next Steps

This is a **working MVP** with a **stubbed ML pipeline**. To implement the full PRD:

1. **Replace dummy pipeline** in `backend/app/tasks.py`:
   - Add FFmpeg audio normalization
   - Integrate Silero VAD
   - Add Pyannote speaker diarization
   - Integrate Faster-Whisper ASR
   - Add local LLM inference (vLLM/llama.cpp)

2. **Expand database models**:
   - Add `transcripts` table
   - Add `processing_jobs` table
   - Add `batches` table

3. **Enhance frontend**:
   - Add transcript viewer component
   - Add charts/visualizations (Chart.js)
   - Add real-time WebSocket updates
   - Add advanced filtering/search

4. **Add production features**:
   - Proper migrations (Alembic)
   - Environment-based config
   - Monitoring (Prometheus/Grafana)
   - CI/CD pipeline

---

## 📄 License

This is a development/demo project. Adjust licensing as needed for your use case.

---



If you encounter issues:

1. Check the **Troubleshooting** section above
2. Review Docker logs: `docker-compose logs`
3. Check browser console for frontend errors
4. Verify all services are running: `docker-compose ps`

---


