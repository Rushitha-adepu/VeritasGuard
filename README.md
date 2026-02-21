# 🛡️ Deepfake Psychological Impact Shield

An AI-powered system that detects deepfake media and evaluates its psychological persuasion strength using a **Psychological Persuasion Score (PPS)**.

## 📋 Overview

Unlike traditional deepfake detection systems that only determine if media is fake or real, this system goes further by analyzing:

- **Deepfake Detection**: Identifies manipulated video/audio content
- **Emotional Intensity**: Measures emotional impact and manipulation potential
- **Manipulation Patterns**: Detects propaganda, fear-mongering, and divisive rhetoric
- **Virality Risk**: Estimates potential for widespread dissemination
- **Psychological Persuasion Score (PPS)**: Combines all factors into a single risk metric

## 🏗️ Architecture

```
Frontend (React) → Backend API (FastAPI) → AI Processing Layer → Scoring Engine → Dashboard
```

### System Components

1. **Media Processing Engine**: Extracts frames, audio, and text from uploaded media
2. **Deepfake Detection Engine**: Analyzes video frames for manipulation artifacts
3. **Emotional Intensity Analyzer**: Uses NLP transformers to detect emotional content
4. **Manipulation Pattern Detector**: Identifies propaganda and manipulation techniques
5. **Virality Risk Estimator**: Predicts content spread potential
6. **PPS Engine**: Calculates final psychological persuasion score

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Node.js 18+
- FFmpeg (for video processing)

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python main.py
```

The backend will run on `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will run on `http://localhost:5173`

## 📁 Project Structure

```
deepfake-psychological-shield/
│
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── routes/
│   │   └── analyze.py          # Analysis endpoints
│   ├── services/
│   │   ├── media_processor.py  # Media extraction
│   │   ├── deepfake_detector.py
│   │   ├── emotion_analyzer.py
│   │   ├── manipulation_detector.py
│   │   ├── virality_estimator.py
│   │   └── pps_engine.py       # PPS calculation
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── services/           # API client
│   │   └── App.jsx
│   └── package.json
│
└── README.md
```

## 🎯 Features

### Dashboard Features

- **Media Upload**: Support for video, audio, and text files
- **PPS Gauge**: Visual representation of psychological persuasion score
- **Score Breakdown**: Detailed component scores and contributions
- **Emotion Analysis**: Pie chart showing emotional distribution
- **Manipulation Detection**: List of detected manipulation patterns
- **Risk Classification**: Low/Moderate/High risk badges
- **Detailed Reports**: Comprehensive analysis breakdown

### PPS Scoring

The Psychological Persuasion Score is calculated as:

```
PPS = 0.30 × DeepfakeScore + 
      0.25 × EmotionalIntensity + 
      0.20 × ManipulationScore + 
      0.25 × ViralityRisk
```

**Risk Levels:**
- **0-30**: Low Risk 🟢
- **31-60**: Moderate Risk 🟡
- **61-100**: High Psychological Threat 🔴

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **PyTorch**: Deep learning framework
- **HuggingFace Transformers**: Pre-trained NLP models
- **OpenCV**: Computer vision for video processing
- **Librosa**: Audio analysis
- **Whisper**: Speech-to-text conversion

### Frontend
- **React**: UI framework
- **Vite**: Build tool
- **Tailwind CSS**: Styling
- **Recharts**: Data visualization
- **Axios**: HTTP client

## 📊 API Endpoints

### POST `/api/analyze`
Analyze uploaded media file (video/audio/text)

**Request:**
- `file`: Media file (multipart/form-data)
- `media_type`: Optional media type specification

**Response:**
```json
{
  "status": "success",
  "pps": 65.5,
  "risk_level": "High Psychological Threat",
  "scores": {
    "deepfake_confidence": 70.0,
    "emotional_intensity": 65.0,
    "manipulation_score": 60.0,
    "virality_risk": 70.0
  },
  "breakdown": {...},
  "details": {...}
}
```

### POST `/api/analyze-text`
Analyze text directly

**Request:**
```json
{
  "text": "Your text here..."
}
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the frontend directory:

```env
VITE_API_URL=http://localhost:8000
```

## 📝 Usage Example

1. **Upload Media**: Select a video, audio, or text file
2. **Analysis**: System processes the media through all detection modules
3. **Results**: View PPS score, risk level, and detailed breakdown
4. **Action**: Use risk level to determine content moderation needs

## 🎓 Implementation Notes

### Deepfake Detection
Currently uses heuristic-based detection. In production, integrate with:
- Pre-trained deepfake detection models (e.g., FaceForensics++, DeepFake Detection Challenge models)
- Frame-level CNN classifiers
- Lip-sync analysis

### Emotion Analysis
Uses `j-hartmann/emotion-english-distilroberta-base` model for emotion classification. Can be extended with:
- Audio emotion detection
- Facial expression analysis
- Multimodal emotion fusion

### Manipulation Detection
Pattern-based detection using regex and keyword matching. Can be enhanced with:
- Fine-tuned transformer models
- Attention mechanisms
- Context-aware pattern detection

## 🚧 Future Enhancements

- [ ] Real-time video stream analysis
- [ ] Batch processing for multiple files
- [ ] Export analysis reports (PDF)
- [ ] API rate limiting and authentication
- [ ] Database integration for history tracking
- [ ] Advanced deepfake detection models
- [ ] Multilingual support
- [ ] Mobile app integration

## 📄 License

This project is open source and available for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ for detecting and mitigating psychological manipulation in digital media**
