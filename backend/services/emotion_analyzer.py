import numpy as np
from typing import Dict, Any, Optional

# Optional imports
try:
    from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("Warning: Transformers not available. Using keyword-based emotion analysis.")

try:
    import librosa
    LIBROSA_AVAILABLE = True
except ImportError:
    LIBROSA_AVAILABLE = False

try:
    import torch
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False

class EmotionAnalyzer:
    """Analyzes emotional intensity in text, audio, and video"""
    
    def __init__(self):
        self.text_emotion_model = None
        self.tokenizer = None
        self.details = {}
        self._load_models()
    
    def _load_models(self):
        """Load emotion analysis models"""
        if not (TRANSFORMERS_AVAILABLE and TORCH_AVAILABLE):
            print("Transformers not available. Using keyword-based emotion analysis.")
            self.text_emotion_model = None
            return

        try:
            print("Loading emotion model...")
            self.text_emotion_model = pipeline(
                "text-classification",
                model="j-hartmann/emotion-english-distilroberta-base",
                return_all_scores=True,
                device=-1
            )
            print("Emotion model loaded successfully.")
        except Exception as e:
            print(f"Warning: Could not load emotion model: {e}")
            self.text_emotion_model = None
    
    async def analyze(self, processed_data: Dict[str, Any], media_type: str) -> float:
        """
        Analyze emotional intensity
        
        Returns:
            Emotional intensity score (0-100)
        """
        if media_type == "video":
            return await self._analyze_video(processed_data)
        elif media_type == "audio":
            return await self._analyze_audio(processed_data)
        elif media_type == "text":
            return await self._analyze_text(processed_data)
        else:
            return 0.0
    
    async def _analyze_text(self, processed_data: Dict[str, Any]) -> float:
        """Analyze emotional intensity in text"""
        try:
            text = processed_data.get("text", "")
            if not text or not text.strip():
                return 0.0
            
            # Get emotion scores
            emotions = {}
            if self.text_emotion_model:
                try:
                    # Limit text length to avoid token limits
                    text_to_analyze = text[:512] if len(text) > 512 else text
                    results = self.text_emotion_model(text_to_analyze)
                    if results and len(results) > 0:
                        for result in results[0]:
                            emotions[result['label']] = result['score']
                except Exception as e:
                    print(f"Error using emotion model, falling back to keywords: {e}")
                    emotions = self._keyword_emotion_analysis(text)
            else:
                # Fallback: simple keyword-based analysis
                emotions = self._keyword_emotion_analysis(text)
            
            # Calculate intensity score
            # Negative emotions (anger, fear, disgust) contribute more to intensity
            negative_emotions = ['anger', 'fear', 'disgust', 'sadness']
            positive_emotions = ['joy', 'surprise', 'neutral']
            
            negative_score = sum(emotions.get(emotion, 0) for emotion in negative_emotions)
            positive_score = sum(emotions.get(emotion, 0) for emotion in positive_emotions)
            
            # Intensity is higher for negative emotions
            intensity = (negative_score * 0.7 + positive_score * 0.3) * 100
            
            # Store details
            self.details = {
                "emotions": emotions,
                "negative_score": float(negative_score),
                "positive_score": float(positive_score),
                "intensity": float(intensity)
            }
            
            return min(100.0, max(0.0, intensity))
            
        except Exception as e:
            print(f"Emotion analysis error: {e}")
            return 50.0
    
    def _keyword_emotion_analysis(self, text: str) -> Dict[str, float]:
        """Fallback keyword-based emotion analysis"""
        text_lower = text.lower()
        
        anger_keywords = ['angry', 'rage', 'furious', 'hate', 'attack', 'destroy']
        fear_keywords = ['afraid', 'scared', 'terror', 'panic', 'danger', 'threat']
        disgust_keywords = ['disgusting', 'revolting', 'horrible', 'awful']
        joy_keywords = ['happy', 'joy', 'excited', 'great', 'wonderful']
        sadness_keywords = ['sad', 'depressed', 'sorrow', 'grief']
        
        emotions = {
            'anger': sum(1 for kw in anger_keywords if kw in text_lower) / len(anger_keywords),
            'fear': sum(1 for kw in fear_keywords if kw in text_lower) / len(fear_keywords),
            'disgust': sum(1 for kw in disgust_keywords if kw in text_lower) / len(disgust_keywords),
            'joy': sum(1 for kw in joy_keywords if kw in text_lower) / len(joy_keywords),
            'sadness': sum(1 for kw in sadness_keywords if kw in text_lower) / len(sadness_keywords),
            'neutral': 0.1
        }
        
        # Normalize
        total = sum(emotions.values())
        if total > 0:
            emotions = {k: v / total for k, v in emotions.items()}
        
        return emotions
    
    async def _analyze_audio(self, processed_data: Dict[str, Any]) -> float:
        """Analyze emotional intensity in audio"""
        try:
            audio = processed_data.get("audio")
            text = processed_data.get("text", "")
            
            # Analyze text transcript
            text_score = await self._analyze_text({"text": text}) if text else 0.0
            
            # Analyze audio features
            audio_score = 0.0
            if audio is not None and LIBROSA_AVAILABLE:
                try:
                    # Extract pitch and energy
                    pitches, magnitudes = librosa.piptrack(y=audio, sr=processed_data.get("sample_rate", 16000))
                    pitch_mean = np.mean(pitches[pitches > 0]) if np.any(pitches > 0) else 0
                    
                    # Higher pitch variation can indicate emotional intensity
                    rms = librosa.feature.rms(y=audio)[0]
                    energy_mean = np.mean(rms)
                    
                    # Simple heuristic
                    audio_score = min(100, (pitch_mean / 500 + energy_mean * 50))
                except Exception as e:
                    print(f"Audio analysis error: {e}")
                    audio_score = 0.0
            
            # Combine scores
            intensity = (text_score * 0.6 + audio_score * 0.4)
            
            self.details = {
                "text_score": float(text_score),
                "audio_score": float(audio_score),
                "intensity": float(intensity)
            }
            
            return min(100.0, max(0.0, intensity))
            
        except Exception as e:
            print(f"Audio emotion analysis error: {e}")
            return 50.0
    
    async def _analyze_video(self, processed_data: Dict[str, Any]) -> float:
        """Analyze emotional intensity in video"""
        try:
            # Use text and audio analysis from video
            text_score = await self._analyze_text(processed_data) if processed_data.get("text") else 0.0
            audio_score = await self._analyze_audio(processed_data) if processed_data.get("audio") is not None else 0.0
            
            # Video facial emotion detection would go here
            # For now, combine text and audio
            intensity = (text_score * 0.5 + audio_score * 0.5)
            
            self.details = {
                "text_score": float(text_score),
                "audio_score": float(audio_score),
                "intensity": float(intensity)
            }
            
            return min(100.0, max(0.0, intensity))
            
        except Exception as e:
            print(f"Video emotion analysis error: {e}")
            return 50.0
    
    def get_details(self) -> Dict[str, Any]:
        """Get detailed emotion analysis results"""
        return self.details
