import asyncio
from playwright.async_api import async_playwright
import json
import time
from typing import List, Dict, Optional

class BarkScraper:
    def __init__(self):
        self.browser = None
        self.page = None
        
    async def start_browser(self):
        """Initialize the browser"""
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(headless=False)
        self.page = await self.browser.new_page()
        
    async def close_browser(self):
        """Close the browser"""
        if self.browser:
            await self.browser.close()
            
    async def login_to_bark(self, email: str, password: str):
        """Login to Bark.com"""
        try:
            await self.page.goto("https://www.bark.com/")
            await self.page.wait_for_timeout(2000)
            
            # Look for login button
            login_button = await self.page.locator("text=Log in").first
            if await login_button.is_visible():
                await login_button.click()
                await self.page.wait_for_timeout(2000)
            
            # Enter credentials
            await self.page.fill('input[name="email"]', email)
            await self.page.fill('input[name="password"]', password)
            await self.page.click('button[type="submit"]')
            await self.page.wait_for_timeout(3000)
            
            print("✅ Successfully logged in to Bark.com")
            return True
        except Exception as e:
            print(f"❌ Login failed: {e}")
            return False
    
    async def scrape_leads(self, category: str = "web-development", max_leads: int = 10) -> List[Dict]:
        """Scrape leads from Bark.com"""
        leads = []
        
        try:
            # Navigate to category page
            await self.page.goto(f"https://www.bark.com/{category}/")
            await self.page.wait_for_timeout(3000)
            
            # Scroll to load more leads
            for _ in range(3):
                await self.page.keyboard.press("End")
                await self.page.wait_for_timeout(2000)
            
            # Find lead elements
            lead_elements = await self.page.locator('[data-testid*="lead"], .lead-card, .request-card').all()
            
            print(f"🔍 Found {len(lead_elements)} potential leads")
            
            for i, element in enumerate(lead_elements[:max_leads]):
                try:
                    lead_data = await self.extract_lead_data(element)
                    if lead_data:
                        leads.append(lead_data)
                        print(f"✅ Extracted lead {i+1}: {lead_data['title']}")
                except Exception as e:
                    print(f"❌ Error extracting lead {i+1}: {e}")
                    continue
                    
        except Exception as e:
            print(f"❌ Error scraping leads: {e}")
            
        return leads
    
    async def extract_lead_data(self, element) -> Optional[Dict]:
        """Extract data from a single lead element"""
        try:
            # Extract title
            title_element = await element.locator('h1, h2, h3, .title, [data-testid*="title"]').first
            title = await title_element.text_content() if await title_element.is_visible() else "Unknown"
            
            # Extract description
            desc_element = await element.locator('.description, .details, p, [data-testid*="description"]').first
            description = await desc_element.text_content() if await desc_element.is_visible() else "No description available"
            
            # Extract budget
            budget_element = await element.locator('[data-testid*="budget"], .budget, .price').first
            budget = await budget_element.text_content() if await budget_element.is_visible() else "unknown"
            
            # Extract location
            location_element = await element.locator('[data-testid*="location"], .location, .area').first
            location = await location_element.text_content() if await location_element.is_visible() else "Unknown"
            
            # Clean and structure the data
            lead_data = {
                "title": title.strip()[:100],  # Limit title length
                "description": description.strip()[:500],  # Limit description length
                "budget": budget.strip(),
                "location": location.strip()
            }
            
            return lead_data
            
        except Exception as e:
            print(f"❌ Error extracting lead data: {e}")
            return None
    
    async def run(self, email: str, password: str, category: str = "web-development", max_leads: int = 10, demo_mode: bool = False) -> List[Dict]:
        """Main scraping method"""
        if demo_mode:
            print("🎭 Running in DEMO MODE with sample data")
            return self.get_demo_leads(max_leads)
            
        await self.start_browser()
        
        try:
            # Login
            login_success = await self.login_to_bark(email, password)
            if not login_success:
                return []
            
            # Scrape leads
            leads = await self.scrape_leads(category, max_leads)
            
            return leads
            
        finally:
            await self.close_browser()
    
    def get_demo_leads(self, max_leads: int = 10) -> List[Dict]:
        """Get demo leads for testing"""
        demo_leads = [
            {
                "title": "E-commerce Website Development",
                "description": "Need a professional e-commerce website with payment integration for my online store. Looking for modern design and mobile responsiveness.",
                "budget": "$5000",
                "location": "New York"
            },
            {
                "title": "Mobile App Development",
                "description": "Looking for an iOS and Android app for my restaurant with online ordering system and delivery tracking.",
                "budget": "$3000",
                "location": "Los Angeles"
            },
            {
                "title": "WordPress Website Redesign",
                "description": "Need to redesign my business website with better UI/UX and SEO optimization. Current site is outdated.",
                "budget": "$1500",
                "location": "Chicago"
            },
            {
                "title": "AI Chatbot Integration",
                "description": "Want to integrate AI chatbot into my customer service system to handle common queries and improve response time.",
                "budget": "$4000",
                "location": "San Francisco"
            },
            {
                "title": "Database Optimization",
                "description": "Need help optimizing slow database queries and improving overall application performance.",
                "budget": "$2500",
                "location": "Boston"
            },
            {
                "title": "Quick Logo Design",
                "description": "Need a simple logo for my startup, very urgent project with low budget.",
                "budget": "$50",
                "location": "Miami"
            },
            {
                "title": "Web Application Development",
                "description": "Building a comprehensive web application for project management with team collaboration features.",
                "budget": "$8000",
                "location": "Seattle"
            },
            {
                "title": "API Development",
                "description": "Need RESTful API development for mobile app backend with user authentication and data management.",
                "budget": "$3500",
                "location": "Austin"
            },
            {
                "title": "Website Maintenance",
                "description": "Looking for ongoing website maintenance and security updates for my business website.",
                "budget": "$200",
                "location": "Denver"
            },
            {
                "title": "Machine Learning Model",
                "description": "Need help developing a machine learning model for customer churn prediction using historical data.",
                "budget": "$6000",
                "location": "Portland"
            }
        ]
        
        return demo_leads[:max_leads]

# Test function
async def test_scraper():
    scraper = BarkScraper()
    
    # Note: You'll need to provide actual credentials
    email = "your-email@example.com"
    password = "your-password"
    
    leads = await scraper.run(email, password, "web-development", 5)
    
    print(f"\n📊 Scraped {len(leads)} leads:")
    for i, lead in enumerate(leads, 1):
        print(f"\n{i}. {lead['title']}")
        print(f"   Description: {lead['description'][:100]}...")
        print(f"   Budget: {lead['budget']}")
        print(f"   Location: {lead['location']}")
    
    return leads

if __name__ == "__main__":
    asyncio.run(test_scraper())
