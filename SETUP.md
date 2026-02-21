# Setup Guide

## Quick Start Instructions

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Note: FFmpeg is required for video processing
# Install FFmpeg:
# Windows: Download from https://ffmpeg.org/download.html
# macOS: brew install ffmpeg
# Linux: sudo apt-get install ffmpeg

# Run the backend server
python main.py
```

The backend API will be available at `http://localhost:8000`

### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

### 3. Testing the System

1. Open `http://localhost:5173` in your browser
2. Upload a video, audio, or text file
3. Or paste text directly for analysis
4. View the analysis results with PPS score and breakdown

## Troubleshooting

### Backend Issues

**Import Errors:**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.9+)

**Whisper Model Download:**
- First run will download Whisper model (~150MB)
- Ensure stable internet connection

**FFmpeg Not Found:**
- Install FFmpeg and ensure it's in your PATH
- Test with: `ffmpeg -version`

### Frontend Issues

**Port Already in Use:**
- Change port in `vite.config.js` or kill process using port 5173

**API Connection Errors:**
- Ensure backend is running on port 8000
- Check CORS settings in `backend/main.py`

**Build Errors:**
- Clear node_modules and reinstall: `rm -rf node_modules && npm install`

## Production Deployment

### Backend (Docker)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend (Build)

```bash
cd frontend
npm run build
# Serve dist/ folder with any static file server
```

## Environment Variables

### Backend
No environment variables required for basic setup.

### Frontend
Create `.env` file:
```
VITE_API_URL=http://localhost:8000
```

For production, update to your backend URL.
