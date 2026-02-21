import os

# 🔥 Add FFmpeg bin path manually (VERY IMPORTANT)
os.environ["PATH"] += os.pathsep + r"C:\Users\ADEPU RUSHITHA\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin"

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from routes.analyze import router as analyze_router

app = FastAPI(
    title="Deepfake Psychological Impact Shield",
    description="AI-powered system that detects deepfake media and evaluates psychological persuasion strength",
    version="1.0.0"
)

# ✅ Enable CORS (React frontend support)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite default
        "http://localhost:3000"   # React default
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include Analysis Routes
app.include_router(analyze_router, prefix="/api", tags=["analysis"])

# ✅ Root Endpoint
@app.get("/")
async def root():
    return {
        "message": "Deepfake Psychological Impact Shield API",
        "status": "running",
        "version": "1.0.0"
    }

# ✅ Health Check Endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# ✅ Run Server
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)