from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Form, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os
from pathlib import Path

# Initialize database
def init_db():
    db_path = "kanban.db"
    if not os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        conn.close()
    return db_path

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

# Add CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory session store (for MVP)
sessions = set()

@app.post("/api/login")
async def login(username: str = Form(...), password: str = Form(...)):
    if username == "user" and password == "password":
        session_id = f"session_{len(sessions)}"
        sessions.add(session_id)
        response = JSONResponse(content={"success": True})
        response.set_cookie(key="session_id", value=session_id, httponly=True)
        return response
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/api/logout")
async def logout(request: Request):
    # remove server-side session if present
    session_id = request.cookies.get("session_id")
    if session_id and session_id in sessions:
        sessions.discard(session_id)
    response = JSONResponse(content={"success": True})
    response.delete_cookie("session_id")
    return response

def verify_session(request):
    session_id = request.cookies.get("session_id")
    return session_id in sessions

@app.get("/api/hello")
async def hello():
    return JSONResponse(content={"message": "hello"})

from fastapi import Request

@app.get("/api/kanban")
async def get_kanban(request: Request):
    if not verify_session(request):
        raise HTTPException(status_code=401, detail="Not authenticated")
    # placeholder empty board
    return JSONResponse(content={"columns": [], "cards": {}})

# Mount static files with a catch-all for SPA routing
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/{full_path:path}")
async def serve_spa(full_path: str):
    """Serve index.html for all routes to support SPA routing."""
    # avoid intercepting API requests
    if full_path.startswith("api/"):
        return JSONResponse(status_code=404, content={"detail": "Not found"})

    static_dir = Path("static")

    # If it's a file in static, let StaticFiles handle it
    file_path = static_dir / full_path
    if file_path.exists() and file_path.is_file():
        return FileResponse(file_path)

    # Otherwise serve index.html for SPA routing
    index_path = static_dir / "index.html"
    if index_path.exists():
        return FileResponse(index_path, media_type="text/html")

    return {"error": "Not found"}, 404

@app.get("/")
async def root():
    """Serve the root index.html."""
    index_path = Path("static/index.html")
    if index_path.exists():
        return FileResponse(index_path, media_type="text/html")
    return {"error": "index.html not found"}, 404