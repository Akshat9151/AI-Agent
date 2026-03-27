import openai
import os
from typing import Dict, Optional
from dotenv import load_dotenv

load_dotenv()

class PitchGenerator:
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )
        
    def generate_pitch(self, title: str, description: str, location: str) -> str:
        """Generate a personalized 3-paragraph pitch"""
        
        prompt = f"""You are a professional freelancer writing a proposal.

Write a 3-paragraph personalized pitch.

Rules:
- Mention at least 2 specific details from the lead
- Sound human and professional
- Show understanding of the requirement
- Keep it concise

Lead:
Title: {title}
Description: {description}
Location: {location}

Output:
3 paragraphs only"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional freelancer writing compelling proposals. Always write exactly 3 paragraphs."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=400
            )
            
            pitch = response.choices[0].message.content.strip()
            
            # Ensure we have exactly 3 paragraphs
            paragraphs = pitch.split('\n\n')
            if len(paragraphs) > 3:
                pitch = '\n\n'.join(paragraphs[:3])
            elif len(paragraphs) < 3:
                # If we got fewer paragraphs, pad with relevant content
                while len(paragraphs) < 3:
                    paragraphs.append("I look forward to discussing this project further and demonstrating how I can help achieve your goals.")
                pitch = '\n\n'.join(paragraphs)
            
            return pitch
            
        except Exception as e:
            print(f"❌ Pitch generation error: {e}")
            return f"Hello, I'm interested in your {title} project in {location}. Based on your requirements, I believe I can help you achieve your goals. I look forward to discussing this project further with you."
    
    def generate_pitch_with_context(self, lead_data: Dict, evaluation_score: float) -> str:
        """Generate pitch with additional context from evaluation"""
        
        title = lead_data.get('title', 'Unknown Project')
        description = lead_data.get('description', 'No description available')
        location = lead_data.get('location', 'Unknown location')
        budget = lead_data.get('budget', 'unknown')
        
        # Add budget context if available
        budget_context = ""
        if budget != "unknown" and budget != "":
            budget_context = f"Budget: {budget}\n"
        
        prompt = f"""You are a professional freelancer writing a proposal.

Write a 3-paragraph personalized pitch.

Rules:
- Mention at least 2 specific details from the lead
- Sound human and professional
- Show understanding of the requirement
- Keep it concise
- Reference the budget if mentioned

Lead:
Title: {title}
Description: {description}
{budget_context}Location: {location}

Output:
3 paragraphs only"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional freelancer writing compelling proposals. Always write exactly 3 paragraphs."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=400
            )
            
            pitch = response.choices[0].message.content.strip()
            
            # Ensure we have exactly 3 paragraphs
            paragraphs = pitch.split('\n\n')
            if len(paragraphs) > 3:
                pitch = '\n\n'.join(paragraphs[:3])
            elif len(paragraphs) < 3:
                while len(paragraphs) < 3:
                    paragraphs.append("I look forward to discussing this project further and demonstrating how I can help achieve your goals.")
                pitch = '\n\n'.join(paragraphs)
            
            return pitch
            
        except Exception as e:
            print(f"❌ Pitch generation error: {e}")
            return f"Hello, I'm interested in your {title} project in {location}. Based on your requirements, I believe I can help you achieve your goals. I look forward to discussing this project further with you."

# Test function
def test_pitch_generator():
    generator = PitchGenerator()
    
    # Test with a good lead
    pitch = generator.generate_pitch(
        title="E-commerce Website Development",
        description="Need a professional e-commerce website with payment integration for my online store. Budget is around $5000.",
        location="New York"
    )
    
    print("🎯 Generated Pitch:")
    print(pitch)
    print(f"\nParagraphs: {len(pitch.split('\n\n'))}")
    
    # Test with context
    lead_data = {
        "title": "Mobile App Development",
        "description": "Looking for an iOS and Android app for my restaurant with online ordering system",
        "budget": "$3000",
        "location": "Los Angeles"
    }
    
    pitch_with_context = generator.generate_pitch_with_context(lead_data, 0.9)
    
    print("\n🎯 Generated Pitch with Context:")
    print(pitch_with_context)

if __name__ == "__main__":
    test_pitch_generator()
