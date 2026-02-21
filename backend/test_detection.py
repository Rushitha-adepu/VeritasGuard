"""Quick test script to verify fake detection is working"""
import asyncio
from services.manipulation_detector import ManipulationDetector
from services.emotion_analyzer import EmotionAnalyzer
from services.virality_estimator import ViralityEstimator
from services.pps_engine import PPSEngine

async def test_fake_detection():
    """Test fake content detection"""
    
    # Test cases
    test_messages = [
        "This is fake news! Act now before it's too late! Secret information revealed!",
        "URGENT: The government is hiding the truth. Share this immediately!",
        "This is a normal message about the weather today.",
        "Deepfake video exposed! They don't want you to know this secret!",
        "Fake news alert! This is fabricated content designed to mislead you!"
    ]
    
    detector = ManipulationDetector()
    emotion_analyzer = EmotionAnalyzer()
    virality_estimator = ViralityEstimator()
    pps_engine = PPSEngine()
    
    print("=" * 60)
    print("FAKE CONTENT DETECTION TEST")
    print("=" * 60)
    
    for i, message in enumerate(test_messages, 1):
        print(f"\nTest {i}: {message[:50]}...")
        print("-" * 60)
        
        processed_data = {"text": message, "type": "text"}
        
        try:
            manipulation_score = await detector.detect(processed_data, "text")
            emotion_score = await emotion_analyzer.analyze(processed_data, "text")
            virality_score = await virality_estimator.estimate(processed_data, "text")
            
            pps_result = pps_engine.calculate(
                deepfake_score=0,
                emotion_score=emotion_score,
                manipulation_score=manipulation_score,
                virality_score=virality_score
            )
            
            print(f"Manipulation Score: {manipulation_score:.1f}")
            print(f"Emotion Score: {emotion_score:.1f}")
            print(f"Virality Score: {virality_score:.1f}")
            print(f"PPS Score: {pps_result['score']:.1f}")
            print(f"Risk Level: {pps_result['risk_level']}")
            
            # Show detected patterns
            details = detector.get_details()
            if details.get('detected_patterns'):
                print("Detected Patterns:")
                for pattern in details['detected_patterns']:
                    print(f"  - {pattern['type']}: {pattern['count']} occurrences")
        
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_fake_detection())
