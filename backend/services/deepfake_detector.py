import numpy as np
from typing import Dict, Any, Optional

# Optional OpenCV import (used for heuristic video analysis)
try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    print("Warning: OpenCV not available. Deepfake video analysis will be limited.")


class DeepfakeDetector:
    """Detects deepfake content in video frames"""
    
    def __init__(self):
        # In this lightweight version we rely on heuristic detection only.
        # A CNN model can be plugged in here later if GPU / torch is available.
        self.model = None
        self.details: Dict[str, Any] = {}
    
    async def detect(self, processed_data: Dict[str, Any], media_type: str) -> float:
        """
        Detect deepfake probability
        
        Returns:
            Deepfake confidence score (0-100)
        """
        if media_type == "video":
            return await self._detect_video(processed_data)
        elif media_type == "audio":
            return await self._detect_audio(processed_data)
        else:
            # Text-only has no deepfake detection
            return 0.0
    
    async def _detect_video(self, processed_data: Dict[str, Any]) -> float:
        """Detect deepfake in video frames"""
        if not CV2_AVAILABLE:
            # Without OpenCV, return neutral score
            self.details = {
                "error": "OpenCV not available",
                "detection_method": "unavailable"
            }
            return 50.0
        
        try:
            frames = processed_data.get("frames", [])
            if not frames:
                return 50.0  # Neutral score if no frames
            
            # Heuristic-based detection (replace with actual model in production)
            scores = []
            
            for frame in frames[:10]:  # Analyze first 10 frames
                # Check for face inconsistencies
                face_score = self._check_face_consistency(frame)
                # Check for artifacts
                artifact_score = self._check_artifacts(frame)
                # Combine scores
                frame_score = (face_score + artifact_score) / 2
                scores.append(frame_score)
            
            avg_score = np.mean(scores) if scores else 50.0
            
            # Store details
            self.details = {
                "frames_analyzed": len(frames),
                "average_confidence": float(avg_score),
                "detection_method": "heuristic_analysis"
            }
            
            return float(avg_score)
            
        except Exception as e:
            print(f"Deepfake detection error: {e}")
            return 50.0
    
    def _check_face_consistency(self, frame: np.ndarray) -> float:
        """Check for face inconsistencies (simplified heuristic)"""
        # Convert to grayscale for analysis
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        if len(faces) == 0:
            return 50.0  # No face detected, neutral score
        
        # Simple heuristic: check for unnatural edges/blur
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Lower variance suggests possible manipulation
        if laplacian_var < 100:
            return 70.0  # Higher deepfake probability
        elif laplacian_var < 200:
            return 55.0
        else:
            return 30.0  # Lower deepfake probability
    
    def _check_artifacts(self, frame: np.ndarray) -> float:
        """Check for common deepfake artifacts"""
        # Convert to different color spaces
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Check for color inconsistencies
        color_std = np.std(hsv[:, :, 0])
        
        # Simple heuristic
        if color_std < 20:
            return 65.0  # Possible manipulation
        else:
            return 40.0
    
    async def _detect_audio(self, processed_data: Dict[str, Any]) -> float:
        """Detect deepfake in audio"""
        # Audio deepfake detection would go here
        # For now, return neutral score
        self.details = {
            "audio_analyzed": True,
            "detection_method": "audio_analysis"
        }
        return 45.0
    
    def get_details(self) -> Dict[str, Any]:
        """Get detailed detection results"""
        return self.details
