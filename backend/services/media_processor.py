import os
from typing import Dict, Any, Optional

# Optional imports - system works without them
try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    print("Warning: OpenCV not available. Video processing will be limited.")

try:
    import librosa
    LIBROSA_AVAILABLE = True
except ImportError:
    LIBROSA_AVAILABLE = False
    print("Warning: Librosa not available. Audio processing will be limited.")

try:
    from moviepy.editor import VideoFileClip
    MOVIEPY_AVAILABLE = True
except ImportError:
    MOVIEPY_AVAILABLE = False
    print("Warning: MoviePy not available. Video processing will be limited.")

try:
    import whisper
    WHISPER_AVAILABLE = True
except ImportError:
    WHISPER_AVAILABLE = False
    print("Warning: Whisper not available. Speech-to-text will be limited.")

import numpy as np

class MediaProcessor:
    """Processes video, audio, and text inputs for analysis"""
    
    def __init__(self):
        self.whisper_model = None
        self._load_whisper_model()
    
    def _load_whisper_model(self):
        """Lazy load Whisper model"""
        if not WHISPER_AVAILABLE:
            print("Whisper not available.")
            self.whisper_model = None
            return
            
        try:
            print("Loading Whisper model (tiny)...")
            self.whisper_model = whisper.load_model("tiny")
            print("Whisper model loaded successfully.")
        except Exception as e:
            print(f"Warning: Could not load Whisper model: {e}")
            self.whisper_model = None
    
    async def process(self, file_path: str, media_type: str) -> Dict[str, Any]:
        """
        Process media file and extract features
        
        Returns:
            Dictionary with extracted features (frames, audio, text, etc.)
        """
        processed_data = {
            "type": media_type,
            "file_path": file_path
        }
        
        if media_type == "video":
            return await self._process_video(file_path)
        elif media_type == "audio":
            return await self._process_audio(file_path)
        elif media_type == "text":
            return await self._process_text(file_path)
        else:
            raise ValueError(f"Unsupported media type: {media_type}")
    
    async def _process_video(self, file_path: str) -> Dict[str, Any]:
        """Extract frames, audio, and transcript from video"""
        if not CV2_AVAILABLE:
            # Fallback: return basic video info
            return {
                "type": "video",
                "frames": [],
                "audio": None,
                "sample_rate": None,
                "text": "",
                "fps": 30,
                "total_frames": 0,
                "error": "OpenCV not available"
            }
        try:
            # Extract frames
            cap = cv2.VideoCapture(file_path)
            frames = []
            frame_count = 0
            max_frames = 30  # Sample frames for analysis
            
            fps = cap.get(cv2.CAP_PROP_FPS)
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            frame_interval = max(1, total_frames // max_frames)
            
            while cap.isOpened() and len(frames) < max_frames:
                ret, frame = cap.read()
                if not ret:
                    break
                
                if frame_count % frame_interval == 0:
                    frames.append(frame)
                
                frame_count += 1
            
            cap.release()
            
            # Extract audio
            audio_path = None
            try:
                if not MOVIEPY_AVAILABLE:
                    raise ImportError("MoviePy not available")
                video_clip = VideoFileClip(file_path)
                audio_path = file_path.replace('.mp4', '_temp_audio.wav').replace('.avi', '_temp_audio.wav').replace('.mov', '_temp_audio.wav')
                video_clip.audio.write_audiofile(audio_path, verbose=False, logger=None)
                video_clip.close()
                
                if LIBROSA_AVAILABLE:
                    audio_data, sr = librosa.load(audio_path, sr=16000)
                else:
                    audio_data = None
                    sr = None
            except Exception as e:
                print(f"Warning: Could not extract audio: {e}")
                audio_data = None
                sr = None
            
            # Extract text transcript
            text = ""
            if audio_path and os.path.exists(audio_path) and self.whisper_model:
                try:
                    result = self.whisper_model.transcribe(audio_path)
                    text = result.get("text", "")
                except Exception as e:
                    print(f"Warning: Could not transcribe audio: {e}")
            
            # Clean up temp audio file
            if audio_path and os.path.exists(audio_path):
                try:
                    os.remove(audio_path)
                except:
                    pass
            
            return {
                "type": "video",
                "frames": frames,
                "audio": audio_data,
                "sample_rate": sr,
                "text": text,
                "fps": fps,
                "total_frames": total_frames
            }
            
        except Exception as e:
            raise Exception(f"Video processing failed: {str(e)}")
    
    async def _process_audio(self, file_path: str) -> Dict[str, Any]:
        """Extract audio features and transcript"""
        if not LIBROSA_AVAILABLE:
            return {
                "type": "audio",
                "audio": None,
                "sample_rate": None,
                "text": "",
                "error": "Librosa not available"
            }
        try:
            # Load audio
            audio_data, sr = librosa.load(file_path, sr=16000)
            
            # Extract text transcript
            text = ""
            if self.whisper_model:
                try:
                    result = self.whisper_model.transcribe(file_path)
                    text = result.get("text", "")
                except:
                    pass
            
            return {
                "type": "audio",
                "audio": audio_data,
                "sample_rate": sr,
                "text": text
            }
            
        except Exception as e:
            raise Exception(f"Audio processing failed: {str(e)}")
    
    async def _process_text(self, file_path: str) -> Dict[str, Any]:
        """Read text file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            
            return {
                "type": "text",
                "text": text
            }
            
        except Exception as e:
            raise Exception(f"Text processing failed: {str(e)}")
