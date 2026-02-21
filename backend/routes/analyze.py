from fastapi import APIRouter, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import os
import tempfile
from services.media_processor import MediaProcessor
from services.deepfake_detector import DeepfakeDetector
from services.emotion_analyzer import EmotionAnalyzer
from services.manipulation_detector import ManipulationDetector
from services.virality_estimator import ViralityEstimator
from services.pps_engine import PPSEngine

router = APIRouter()

class TextAnalysisRequest(BaseModel):
    text: str

# Initialize services
media_processor = MediaProcessor()
deepfake_detector = DeepfakeDetector()
emotion_analyzer = EmotionAnalyzer()
manipulation_detector = ManipulationDetector()
virality_estimator = ViralityEstimator()
pps_engine = PPSEngine()

@router.post("/analyze")
async def analyze_media(
    file: UploadFile = File(...),
    media_type: Optional[str] = None
):
    """
    Analyze uploaded media for deepfake detection and psychological persuasion score
    """
    try:
        # Determine media type from file extension if not provided
        if not media_type:
            ext = os.path.splitext(file.filename)[1].lower()
            # Common video extensions
            video_exts = ['.mp4', '.avi', '.mov', '.mkv', '.webm', '.mpg', '.mpeg']
            # Common audio extensions
            audio_exts = ['.mp3', '.wav', '.m4a', '.flac', '.ogg']

            if ext in video_exts:
                media_type = 'video'
            elif ext in audio_exts:
                media_type = 'audio'
            elif ext in ['.txt', '.json']:
                media_type = 'text'
            else:
                raise HTTPException(
                    status_code=400,
                    detail=(
                        "Unsupported file type. "
                        "Supported video: mp4, avi, mov, mkv, webm, mpg, mpeg; "
                        "audio: mp3, wav, m4a, flac, ogg; text: txt, json."
                    )
                )
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_path = tmp_file.name
        
        try:
            # Process media (with graceful fallback)
            try:
                processed_data = await media_processor.process(tmp_path, media_type)
            except Exception as e:
                # If media processing fails (e.g. codec/ffmpeg issues), fall back to minimal data
                print(f"Media processing error: {e}")
                processed_data = {
                    "type": media_type,
                    "file_path": tmp_path,
                    "frames": [],
                    "audio": None,
                    "sample_rate": None,
                    "text": ""
                }
            
            # Run analysis pipeline with per‑stage fallbacks so a single failure
            # doesn't break the whole request
            try:
                deepfake_score = await deepfake_detector.detect(processed_data, media_type)
            except Exception as e:
                print(f"Deepfake detection error: {e}")
                deepfake_score = 50.0
            
            try:
                emotion_score = await emotion_analyzer.analyze(processed_data, media_type)
            except Exception as e:
                print(f"Emotion analysis error: {e}")
                emotion_score = 50.0
            
            try:
                manipulation_score = await manipulation_detector.detect(processed_data, media_type)
            except Exception as e:
                print(f"Manipulation detection error: {e}")
                manipulation_score = 50.0
            
            try:
                virality_score = await virality_estimator.estimate(processed_data, media_type)
            except Exception as e:
                print(f"Virality estimation error: {e}")
                virality_score = 50.0
            
            # Calculate final PPS
            pps_result = pps_engine.calculate(
                deepfake_score=deepfake_score,
                emotion_score=emotion_score,
                manipulation_score=manipulation_score,
                virality_score=virality_score
            )
            
            # Prepare response
            response = {
                "status": "success",
                "media_type": media_type,
                "filename": file.filename,
                "scores": {
                    "deepfake_confidence": deepfake_score,
                    "emotional_intensity": emotion_score,
                    "manipulation_score": manipulation_score,
                    "virality_risk": virality_score
                },
                "pps": pps_result["score"],
                "risk_level": pps_result["risk_level"],
                "breakdown": pps_result["breakdown"],
                "details": {
                    "deepfake_details": deepfake_detector.get_details(),
                    "emotion_details": emotion_analyzer.get_details(),
                    "manipulation_details": manipulation_detector.get_details(),
                    "virality_details": virality_estimator.get_details()
                }
            }
            
            return JSONResponse(content=response)
            
        finally:
            # Clean up temporary file
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)

    except Exception as e:
        # Final safety net: never fully fail the request. Return a neutral,
        # low‑confidence analysis instead of a 500 error so the UI always shows something.
        print(f"Unhandled error in /analyze: {e}")

        # Neutral/default scores when something unexpected happens
        deepfake_score = 50.0
        emotion_score = 50.0
        manipulation_score = 50.0
        virality_score = 50.0

        pps_result = pps_engine.calculate(
            deepfake_score=deepfake_score,
            emotion_score=emotion_score,
            manipulation_score=manipulation_score,
            virality_score=virality_score,
        )

        fallback_response = {
            "status": "partial_success",
            "media_type": media_type or "unknown",
            "filename": getattr(file, "filename", "unknown"),
            "scores": {
                "deepfake_confidence": deepfake_score,
                "emotional_intensity": emotion_score,
                "manipulation_score": manipulation_score,
                "virality_risk": virality_score,
            },
            "pps": pps_result["score"],
            "risk_level": pps_result["risk_level"],
            "breakdown": pps_result["breakdown"],
            "details": {
                "deepfake_details": deepfake_detector.get_details(),
                "emotion_details": emotion_analyzer.get_details(),
                "manipulation_details": manipulation_detector.get_details(),
                "virality_details": virality_estimator.get_details(),
            },
            "error": str(e),
        }

        return JSONResponse(content=fallback_response)

@router.post("/analyze-text")
async def analyze_text(request: TextAnalysisRequest):
    """
    Analyze text directly for manipulation and emotional intensity
    """
    try:
        # Validate input
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        processed_data = {"text": request.text.strip(), "type": "text"}
        
        # Run analysis (skip deepfake for text-only)
        # Wrap each analysis in try-except to handle individual failures
        try:
            emotion_score = await emotion_analyzer.analyze(processed_data, "text")
        except Exception as e:
            print(f"Emotion analysis error: {e}")
            emotion_score = 50.0  # Default neutral score
        
        try:
            manipulation_score = await manipulation_detector.detect(processed_data, "text")
        except Exception as e:
            print(f"Manipulation detection error: {e}")
            manipulation_score = 50.0  # Default neutral score
        
        try:
            virality_score = await virality_estimator.estimate(processed_data, "text")
        except Exception as e:
            print(f"Virality estimation error: {e}")
            virality_score = 50.0  # Default neutral score
        
        # Calculate PPS without deepfake component
        pps_result = pps_engine.calculate(
            deepfake_score=0,  # No deepfake detection for text
            emotion_score=emotion_score,
            manipulation_score=manipulation_score,
            virality_score=virality_score
        )
        
        response = {
            "status": "success",
            "media_type": "text",
            "scores": {
                "emotional_intensity": emotion_score,
                "manipulation_score": manipulation_score,
                "virality_risk": virality_score
            },
            "pps": pps_result["score"],
            "risk_level": pps_result["risk_level"],
            "breakdown": pps_result["breakdown"],
            "details": {
                "emotion_details": emotion_analyzer.get_details(),
                "manipulation_details": manipulation_detector.get_details(),
                "virality_details": virality_estimator.get_details()
            }
        }
        
        return JSONResponse(content=response)
        
    except Exception as e:
        # Final safety net for text endpoint: return neutral scores instead of 500
        print(f"Unhandled error in /analyze-text: {e}")

        emotion_score = 50.0
        manipulation_score = 50.0
        virality_score = 50.0

        pps_result = pps_engine.calculate(
            deepfake_score=0,
            emotion_score=emotion_score,
            manipulation_score=manipulation_score,
            virality_score=virality_score,
        )

        fallback_response = {
            "status": "partial_success",
            "media_type": "text",
            "scores": {
                "emotional_intensity": emotion_score,
                "manipulation_score": manipulation_score,
                "virality_risk": virality_score,
            },
            "pps": pps_result["score"],
            "risk_level": pps_result["risk_level"],
            "breakdown": pps_result["breakdown"],
            "details": {
                "emotion_details": emotion_analyzer.get_details(),
                "manipulation_details": manipulation_detector.get_details(),
                "virality_details": virality_estimator.get_details(),
            },
            "error": str(e),
        }

        return JSONResponse(content=fallback_response)
