import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from middleware.auth_middleware import AuthMiddleware
from routers import auth, chat, dashboard, documents, health

load_dotenv()

app = FastAPI(
    title="AI Academic Agent",
    description="AI Virtual Assistant for Academic, Faculty & Student Information Intelligence",
    version="1.0.0",
)

# CORS — allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:3000")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Auth middleware — JWT validation on every request
app.add_middleware(AuthMiddleware)

# Routers
app.include_router(health.router, tags=["Health"])
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(chat.router, tags=["Chat"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
app.include_router(documents.router, prefix="/documents", tags=["Documents"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
