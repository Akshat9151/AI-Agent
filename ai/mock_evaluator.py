import json
import random
from typing import Dict, Optional

class MockLeadEvaluator:
    """Mock evaluator for testing without OpenAI API"""
    
    def __init__(self):
        pass
        
    def evaluate_lead(self, title: str, description: str, budget: str, location: str) -> Dict:
        """Mock evaluation based on simple rules"""
        
        score = 0.0
        reason = ""
        
        # Budget scoring
        if budget != "unknown" and budget != "":
            if any(x in budget.lower() for x in ["5000", "4000", "3000", "2000", "8000", "6000"]):
                score += 0.4
                budget_reason = "Good budget indicated"
            elif any(x in budget.lower() for x in ["50", "100", "200"]):
                score += 0.1
                budget_reason = "Low budget"
            else:
                score += 0.2
                budget_reason = "Budget mentioned"
        else:
            budget_reason = "No budget specified"
        
        # Title/Description scoring
        high_value_keywords = ["e-commerce", "web application", "api", "machine learning", "ai", "mobile app", "database"]
        low_value_keywords = ["quick", "urgent", "simple", "basic", "logo", "fix"]
        
        text = (title + " " + description).lower()
        
        if any(keyword in text for keyword in high_value_keywords):
            score += 0.4
            tech_reason = "High-value tech project"
        elif any(keyword in text for keyword in low_value_keywords):
            score += 0.1
            tech_reason = "Low-value/simple project"
        else:
            score += 0.3
            tech_reason = "Standard project"
        
        # Description quality scoring
        if len(description) > 100:
            score += 0.2
            desc_reason = "Detailed description"
        else:
            score += 0.1
            desc_reason = "Brief description"
        
        # Ensure score is between 0 and 1
        score = min(1.0, max(0.0, score))
        
        reason = f"{budget_reason}, {tech_reason}, {desc_reason}"
        
        return {
            "score": score,
            "reason": reason
        }
    
    def is_high_quality_lead(self, score: float, threshold: float = 0.8) -> bool:
        """Check if lead meets quality threshold"""
        return score >= threshold

# Test function
def test_mock_evaluator():
    evaluator = MockLeadEvaluator()
    
    # Test with a good lead
    good_lead = evaluator.evaluate_lead(
        title="E-commerce Website Development",
        description="Need a professional e-commerce website with payment integration for my online store. Budget is around $5000.",
        budget="$5000",
        location="New York"
    )
    
    print("🎯 Good Lead Evaluation:")
    print(f"Score: {good_lead['score']}")
    print(f"Reason: {good_lead['reason']}")
    print(f"High Quality: {evaluator.is_high_quality_lead(good_lead['score'])}")
    
    # Test with a bad lead
    bad_lead = evaluator.evaluate_lead(
        title="Quick logo fix",
        description="Need someone to fix my logo, very urgent, budget $50",
        budget="$50",
        location="Unknown"
    )
    
    print("\n❌ Bad Lead Evaluation:")
    print(f"Score: {bad_lead['score']}")
    print(f"Reason: {bad_lead['reason']}")
    print(f"High Quality: {evaluator.is_high_quality_lead(bad_lead['score'])}")

if __name__ == "__main__":
    test_mock_evaluator()
