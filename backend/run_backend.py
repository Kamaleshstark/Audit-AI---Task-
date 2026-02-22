"""
Runs the Audit AI backend locally — no Docker, no Redis, no MinIO needed.
Uses SQLite (file-based DB) and saves uploads to a local folder.

Usage:
  cd d:\\task\\backend
  pip install -r requirements.txt
  python init_db.py
  python run_backend.py

Then open: http://localhost:8000/docs
"""
import os
import sys

# Force local-dev settings before any app code is imported
os.environ["DATABASE_URL"] = "sqlite:///./auditai.db"
os.environ["USE_LOCAL_STORAGE"] = "true"

import uvicorn  # noqa: E402

if __name__ == "__main__":
    print("=" * 50)
    print("  Audit AI Backend — Local Dev Mode")
    print("=" * 50)
    print("  API:   http://localhost:8000")
    print("  Docs:  http://localhost:8000/docs")
    print("  Press Ctrl+C to stop")
    print("=" * 50)
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
