import openai
import json
import os
from typing import Dict, Optional
from dotenv import load_dotenv

load_dotenv()

class LeadEvaluator:
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )
        
    def evaluate_lead(self, title: str, description: str, budget: str, location: str) -> Dict:
        """Evaluate a lead and return score with reasoning"""
        
        prompt = f"""You are an expert business lead evaluator.

Your task is to score a lead between 0.0 and 1.0 based on how well it matches the ideal customer profile.

Ideal Customer Profile:
- High-value projects (budget > $2000)
- Web Development / AI / Software related
- Clear requirements
- Serious buyer intent

Lead Details:
Title: {title}
Description: {description}
Budget: {budget}
Location: {location}

Return ONLY a JSON:
{{
  "score": number between 0 and 1,
  "reason": short explanation
}}"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a lead evaluation expert. Always return valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=150
            )
            
            result = response.choices[0].message.content.strip()
            
            # Parse JSON response
            evaluation = json.loads(result)
            
            # Validate score
            score = float(evaluation.get("score", 0))
            score = max(0.0, min(1.0, score))  # Ensure score is between 0 and 1
            
            return {
                "score": score,
                "reason": evaluation.get("reason", "No reason provided")
            }
            
        except json.JSONDecodeError as e:
            print(f"❌ JSON parsing error: {e}")
            return {"score": 0.0, "reason": "Failed to parse evaluation"}
        except Exception as e:
            print(f"❌ Evaluation error: {e}")
            return {"score": 0.0, "reason": f"Evaluation failed: {str(e)}"}
    
    def is_high_quality_lead(self, score: float, threshold: float = 0.8) -> bool:
        """Check if lead meets quality threshold"""
        return score >= threshold

# Test function
def test_evaluator():
    evaluator = LeadEvaluator()
    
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
    test_evaluator()
