import asyncio
import json
import os
from datetime import datetime
from typing import List, Dict
from dotenv import load_dotenv

from scraper.bark_scraper import BarkScraper
from ai.evaluator import LeadEvaluator
from ai.pitch_generator import PitchGenerator
from ai.mock_evaluator import MockLeadEvaluator

load_dotenv()

class AIAgent:
    def __init__(self, use_mock_evaluator: bool = False):
        self.scraper = BarkScraper()
        self.evaluator = MockLeadEvaluator() if use_mock_evaluator else LeadEvaluator()
        self.pitch_generator = PitchGenerator()
        
    async def run_lead_pipeline(self, 
                               email: str, 
                               password: str, 
                               category: str = "web-development",
                               max_leads: int = 10,
                               score_threshold: float = 0.8,
                               demo_mode: bool = True) -> List[Dict]:
        """Run the complete lead processing pipeline"""
        
        print("🚀 Starting AI Lead Generation Pipeline...")
        print(f"📊 Target: {max_leads} leads from {category}")
        print(f"🎯 Score threshold: {score_threshold}")
        
        # Step 1: Scrape leads
        print("\n🔍 Step 1: Scraping leads from Bark.com...")
        leads = await self.scraper.run(email, password, category, max_leads, demo_mode)
        
        if not leads:
            print("❌ No leads found. Please check your login credentials or try a different category.")
            return []
        
        print(f"✅ Successfully scraped {len(leads)} leads")
        
        # Step 2: Evaluate leads and generate pitches
        print("\n🧠 Step 2: Evaluating leads with AI...")
        high_quality_leads = []
        
        for i, lead in enumerate(leads, 1):
            print(f"\n📝 Processing lead {i}/{len(leads)}: {lead['title']}")
            
            # Evaluate lead
            try:
                evaluation = self.evaluator.evaluate_lead(
                    lead['title'], 
                    lead['description'], 
                    lead['budget'], 
                    lead['location']
                )
            except Exception as e:
                print(f"❌ OpenAI API Error: {e}")
                print("🔄 Switching to mock evaluator...")
                # Fallback to mock evaluator
                mock_evaluator = MockLeadEvaluator()
                evaluation = mock_evaluator.evaluate_lead(
                    lead['title'], 
                    lead['description'], 
                    lead['budget'], 
                    lead['location']
                )
            
            score = evaluation['score']
            reason = evaluation['reason']
            
            print(f"📊 Score: {score:.2f}")
            print(f"💭 Reason: {reason}")
            
            # Check if lead meets threshold
            if self.evaluator.is_high_quality_lead(score, score_threshold):
                print("🎉 HIGH QUALITY LEAD! Generating pitch...")
                
                # Generate pitch
                pitch = self.pitch_generator.generate_pitch_with_context(lead, score)
                
                # Create final lead object
                qualified_lead = {
                    "title": lead['title'],
                    "score": score,
                    "reason": reason,
                    "pitch": pitch,
                    "original_data": lead
                }
                
                high_quality_leads.append(qualified_lead)
                print("✅ Pitch generated successfully!")
                
            else:
                print("❌ Lead below threshold, skipping...")
        
        # Step 3: Save results
        print(f"\n📊 Step 3: Pipeline Complete!")
        print(f"🎯 High-quality leads found: {len(high_quality_leads)}/{len(leads)}")
        
        if high_quality_leads:
            await self.save_results(high_quality_leads)
            self.print_results(high_quality_leads)
        else:
            print("❌ No high-quality leads found. Try lowering the score threshold.")
        
        return high_quality_leads
    
    async def save_results(self, leads: List[Dict]):
        """Save results to JSON file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"leads_{timestamp}.json"
        
        # Create output directory if it doesn't exist
        os.makedirs("output", exist_ok=True)
        
        filepath = os.path.join("output", filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(leads, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Results saved to: {filepath}")
    
    def print_results(self, leads: List[Dict]):
        """Print results in a formatted way"""
        print("\n" + "="*80)
        print("🎉 HIGH QUALITY LEADS")
        print("="*80)
        
        for i, lead in enumerate(leads, 1):
            print(f"\n📌 Lead #{i}")
            print(f"🏷️  Title: {lead['title']}")
            print(f"📊 Score: {lead['score']:.2f}")
            print(f"💭 Reason: {lead['reason']}")
            print(f"💰 Budget: {lead['original_data']['budget']}")
            print(f"📍 Location: {lead['original_data']['location']}")
            print(f"\n📧 Generated Pitch:")
            print("-"*40)
            print(lead['pitch'])
            print("-"*40)
            print("\n" + "="*80)

async def main():
    """Main function to run the AI agent"""
    
    # Get credentials from environment variables or prompt user
    email = os.getenv("BARK_EMAIL")
    password = os.getenv("BARK_PASSWORD")
    
    if not email or not password:
        print("⚠️  Please set BARK_EMAIL and BARK_PASSWORD environment variables")
        print("Or create a .env file with:")
        print("BARK_EMAIL=your-email@example.com")
        print("BARK_PASSWORD=your-password")
        print("OPENAI_API_KEY=your-openai-key")
        return
    
    # Initialize AI agent with mock evaluator (since OpenAI API has issues)
    agent = AIAgent(use_mock_evaluator=True)
    
    # Run pipeline
    try:
        results = await agent.run_lead_pipeline(
            email=email,
            password=password,
            category="web-development",
            max_leads=10,
            score_threshold=0.8
        )
        
        print(f"\n🎊 Pipeline completed! Found {len(results)} high-quality leads.")
        
    except KeyboardInterrupt:
        print("\n⏹️  Pipeline interrupted by user")
    except Exception as e:
        print(f"\n❌ Pipeline failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())
