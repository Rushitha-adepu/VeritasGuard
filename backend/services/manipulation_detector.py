import re
from typing import Dict, Any, List
import numpy as np

class ManipulationDetector:
    """Detects manipulation and propaganda patterns in content"""
    
    def __init__(self):
        self.details = {}
        
        # Manipulation patterns
        self.fear_patterns = [
            r'\b(urgent|emergency|immediate|now|act now|don\'t wait)\b',
            r'\b(danger|threat|attack|destroy|endanger)\b',
            r'\b(crisis|disaster|catastrophe|collapse)\b'
        ]
        
        self.urgency_patterns = [
            r'\b(limited time|expires|deadline|hurry|quickly)\b',
            r'\b(before it\'s too late|last chance|final opportunity)\b'
        ]
        
        self.divisive_patterns = [
            r'\b(us vs them|they vs we|enemy|opponent)\b',
            r'\b(they are|those people|the other side)\b',
            r'\b(we must|we need to|our side|their side)\b'
        ]
        
        self.propaganda_phrases = [
            r'\b(fake news|mainstream media|establishment|deep state)\b',
            r'\b(conspiracy|cover-up|hidden truth|they don\'t want you to know)\b',
            r'\b(believe me|trust me|I\'m telling you|the truth is)\b',
            r'\b(secret|classified|leaked|exposed|revealed)\b',
            r'\b(they are lying|government is hiding|official story)\b'
        ]
        
        # Fake content indicators
        self.fake_indicators = [
            r'\b(fake news|fake|not real|fabricated|made up|false|hoax|scam)\b',
            r'\b(photoshopped|edited|manipulated|doctored|altered)\b',
            r'\b(deepfake|AI generated|synthetic|computer generated|artificial)\b',
            r'\b(clickbait|misleading|deceptive|fraudulent|bogus)\b',
            r'\b(disinformation|misinformation|propaganda|lies)\b'
        ]
        
        # Suspicious patterns
        self.suspicious_patterns = [
            r'\b(too good to be true|unbelievable|impossible)\b',
            r'\b(act now|limited time|exclusive|secret)\b',
            r'\b(guaranteed|100%|proven|scientific)\b'
        ]
        
        self.repetition_patterns = [
            r'\b(\w+)\s+\1\s+\1',  # Word repeated 3+ times
        ]
    
    async def detect(self, processed_data: Dict[str, Any], media_type: str) -> float:
        """
        Detect manipulation patterns
        
        Returns:
            Manipulation score (0-100)
        """
        try:
            text = processed_data.get("text", "")
            if not text or not text.strip():
                return 0.0
            
            return await self._analyze_manipulation(text.strip())
        except Exception as e:
            print(f"Manipulation detection error: {e}")
            return 50.0
    
    async def _analyze_manipulation(self, text: str) -> float:
        """Analyze text for manipulation patterns"""
        try:
            text_lower = text.lower()
            scores = []
            detected_patterns = []
            
            # Check fear-based framing
            fear_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.fear_patterns)
            fear_score = min(100, fear_count * 20)  # Increased sensitivity
            if fear_count > 0:
                detected_patterns.append({"type": "fear_framing", "count": fear_count})
            scores.append(fear_score)
            
            # Check urgency triggers
            urgency_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.urgency_patterns)
            urgency_score = min(100, urgency_count * 20)
            if urgency_count > 0:
                detected_patterns.append({"type": "urgency_triggers", "count": urgency_count})
            scores.append(urgency_score)
            
            # Check divisive rhetoric
            divisive_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.divisive_patterns)
            divisive_score = min(100, divisive_count * 12)
            if divisive_count > 0:
                detected_patterns.append({"type": "divisive_rhetoric", "count": divisive_count})
            scores.append(divisive_score)
            
            # Check propaganda phrases
            propaganda_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.propaganda_phrases)
            propaganda_score = min(100, propaganda_count * 18)
            if propaganda_count > 0:
                detected_patterns.append({"type": "propaganda_phrases", "count": propaganda_count})
            scores.append(propaganda_score)
            
            # Check for repetition
            repetition_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.repetition_patterns)
            repetition_score = min(100, repetition_count * 25)
            if repetition_count > 0:
                detected_patterns.append({"type": "repetition", "count": repetition_count})
            scores.append(repetition_score)
            
            # Check fake content indicators (most important for fake detection)
            fake_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.fake_indicators)
            # Much higher weight for fake indicators - these are strong signals
            fake_score = min(100, fake_count * 50 + (fake_count > 0) * 30)  # Base score + bonus
            if fake_count > 0:
                detected_patterns.append({"type": "fake_indicators", "count": fake_count})
            scores.append(fake_score)
            
            # Check suspicious patterns
            suspicious_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.suspicious_patterns)
            suspicious_score = min(100, suspicious_count * 15)
            if suspicious_count > 0:
                detected_patterns.append({"type": "suspicious_patterns", "count": suspicious_count})
            scores.append(suspicious_score)
            
            # Calculate weighted average (updated weights - prioritize fake indicators)
            # If fake indicators found, boost the score significantly
            if fake_count > 0:
                weights = [0.08, 0.08, 0.12, 0.08, 0.04, 0.50, 0.10]  # Heavily prioritize fake indicators
            else:
                weights = [0.20, 0.15, 0.20, 0.15, 0.10, 0.15, 0.05]  # Normal weights
            
            weighted_score = sum(s * w for s, w in zip(scores, weights))
            
            # Additional boost if multiple manipulation types detected
            pattern_count = len([s for s in scores if s > 20])
            if pattern_count >= 2:
                weighted_score = min(100, weighted_score * 1.3)  # 30% boost for multiple patterns
            elif pattern_count >= 3:
                weighted_score = min(100, weighted_score * 1.5)  # 50% boost for 3+ patterns
            
            # If fake indicators are present, ensure minimum score
            if fake_count > 0 and weighted_score < 40:
                weighted_score = max(weighted_score, 40)  # Minimum 40 if fake indicators found
            
            # Normalize to 0-100
            manipulation_score = min(100.0, weighted_score)
            
            # Store details
            self.details = {
                "manipulation_score": float(manipulation_score),
                "detected_patterns": detected_patterns,
                "component_scores": {
                    "fear_framing": float(fear_score),
                    "urgency_triggers": float(urgency_score),
                    "divisive_rhetoric": float(divisive_score),
                    "propaganda_phrases": float(propaganda_score),
                    "repetition": float(repetition_score),
                    "fake_indicators": float(fake_score),
                    "suspicious_patterns": float(suspicious_score)
                }
            }
            
            return manipulation_score
            
        except Exception as e:
            print(f"Manipulation detection error: {e}")
            return 50.0
    
    def get_details(self) -> Dict[str, Any]:
        """Get detailed manipulation detection results"""
        return self.details
