import re
from typing import Dict, Any
import numpy as np

class ViralityEstimator:
    """Estimates virality risk of content"""
    
    def __init__(self):
        self.details = {}
        
        # Factors that increase virality
        self.shock_keywords = [
            r'\b(shocking|outrageous|unbelievable|incredible|amazing)\b',
            r'\b(exposed|revealed|leaked|secret|hidden)\b'
        ]
        
        self.simple_language_patterns = [
            r'\b(simple|easy|clear|obvious|everyone knows)\b'
        ]
        
        self.call_to_action_patterns = [
            r'\b(share|forward|spread|tell everyone|pass this on)\b',
            r'\b(like|comment|subscribe|follow)\b'
        ]
    
    async def estimate(self, processed_data: Dict[str, Any], media_type: str) -> float:
        """
        Estimate virality risk
        
        Returns:
            Virality risk score (0-100)
        """
        try:
            text = processed_data.get("text", "")
            if not text or not text.strip():
                return 0.0
            
            return await self._estimate_virality(text.strip(), processed_data)
        except Exception as e:
            print(f"Virality estimation error: {e}")
            return 50.0
    
    async def _estimate_virality(self, text: str, processed_data: Dict[str, Any]) -> float:
        """Estimate virality based on multiple factors"""
        try:
            text_lower = text.lower()
            factors = []
            
            # Factor 1: Emotional extremity (from emotion analyzer)
            # This would ideally come from emotion_analyzer, but for now we estimate
            emotional_extremity = self._estimate_emotional_extremity(text_lower)
            factors.append(("emotional_extremity", emotional_extremity))
            
            # Factor 2: Shock language
            shock_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.shock_keywords)
            shock_score = min(100, shock_count * 20)
            factors.append(("shock_language", shock_score))
            
            # Factor 3: Message simplicity (shorter, simpler messages spread faster)
            word_count = len(text.split())
            simplicity_score = 100 if word_count < 50 else max(0, 100 - (word_count - 50) * 2)
            factors.append(("message_simplicity", simplicity_score))
            
            # Factor 4: Call to action
            cta_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in self.call_to_action_patterns)
            cta_score = min(100, cta_count * 25)
            factors.append(("call_to_action", cta_score))
            
            # Factor 5: Topic sensitivity (check for sensitive topics)
            sensitive_topics = [
                r'\b(politics|election|government|president|leader)\b',
                r'\b(health|disease|pandemic|virus|medical)\b',
                r'\b(war|conflict|attack|violence|terror)\b',
                r'\b(money|economy|financial|crisis|bank)\b'
            ]
            topic_count = sum(len(re.findall(pattern, text_lower, re.IGNORECASE)) for pattern in sensitive_topics)
            topic_score = min(100, topic_count * 15)
            factors.append(("topic_sensitivity", topic_score))
            
            # Calculate weighted virality score
            weights = {
                "emotional_extremity": 0.30,
                "shock_language": 0.20,
                "message_simplicity": 0.15,
                "call_to_action": 0.15,
                "topic_sensitivity": 0.20
            }
            
            virality_score = sum(score * weights.get(factor, 0) for factor, score in factors)
            virality_score = min(100.0, max(0.0, virality_score))
            
            # Store details
            self.details = {
                "virality_score": float(virality_score),
                "factors": {factor: float(score) for factor, score in factors},
                "weights": weights
            }
            
            return virality_score
            
        except Exception as e:
            print(f"Virality estimation error: {e}")
            return 50.0
    
    def _estimate_emotional_extremity(self, text: str) -> float:
        """Estimate emotional extremity from text"""
        # Simple heuristic based on emotional keywords
        extreme_emotions = [
            'outrage', 'fury', 'rage', 'terror', 'panic', 'horror',
            'disgust', 'hate', 'despise', 'shock', 'stunned'
        ]
        
        count = sum(1 for emotion in extreme_emotions if emotion in text)
        return min(100, count * 15)
    
    def get_details(self) -> Dict[str, Any]:
        """Get detailed virality estimation results"""
        return self.details
