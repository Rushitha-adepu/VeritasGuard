from typing import Dict, Any

class PPSEngine:
    """Calculates Psychological Persuasion Score (PPS)"""
    
    def __init__(self):
        # Weight configuration
        self.weights = {
            "deepfake": 0.30,
            "emotion": 0.25,
            "manipulation": 0.20,
            "virality": 0.25
        }
    
    def calculate(
        self,
        deepfake_score: float,
        emotion_score: float,
        manipulation_score: float,
        virality_score: float
    ) -> Dict[str, Any]:
        """
        Calculate final PPS score
        
        Args:
            deepfake_score: Deepfake confidence (0-100)
            emotion_score: Emotional intensity (0-100)
            manipulation_score: Manipulation score (0-100)
            virality_score: Virality risk (0-100)
        
        Returns:
            Dictionary with PPS score, risk level, and breakdown
        """
        # Calculate weighted PPS
        pps = (
            self.weights["deepfake"] * deepfake_score +
            self.weights["emotion"] * emotion_score +
            self.weights["manipulation"] * manipulation_score +
            self.weights["virality"] * virality_score
        )
        
        # Determine risk level
        if pps <= 30:
            risk_level = "Low Risk"
            risk_color = "green"
        elif pps <= 60:
            risk_level = "Moderate Risk"
            risk_color = "yellow"
        else:
            risk_level = "High Psychological Threat"
            risk_color = "red"
        
        # Prepare breakdown
        breakdown = {
            "deepfake_contribution": round(self.weights["deepfake"] * deepfake_score, 2),
            "emotion_contribution": round(self.weights["emotion"] * emotion_score, 2),
            "manipulation_contribution": round(self.weights["manipulation"] * manipulation_score, 2),
            "virality_contribution": round(self.weights["virality"] * virality_score, 2)
        }
        
        return {
            "score": round(pps, 2),
            "risk_level": risk_level,
            "risk_color": risk_color,
            "breakdown": breakdown,
            "weights": self.weights
        }
