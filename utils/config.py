import os
from typing import Dict, Any

class Config:
    """Configuration settings for the AI Agent"""
    
    def __init__(self):
        # API Keys
        self.OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        self.BARK_EMAIL = os.getenv("BARK_EMAIL")
        self.BARK_PASSWORD = os.getenv("BARK_PASSWORD")
        
        # Scraping settings
        self.MAX_LEADS = int(os.getenv("MAX_LEADS", 10))
        self.CATEGORY = os.getenv("CATEGORY", "web-development")
        
        # AI settings
        self.SCORE_THRESHOLD = float(os.getenv("SCORE_THRESHOLD", 0.8))
        
        # Browser settings
        self.HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
        
        # Output settings
        self.OUTPUT_DIR = "output"
        
    def validate(self) -> bool:
        """Validate required configuration"""
        required_vars = ["OPENAI_API_KEY", "BARK_EMAIL", "BARK_PASSWORD"]
        
        for var in required_vars:
            if not getattr(self, var):
                print(f"❌ Missing required environment variable: {var}")
                return False
        
        return True
    
    def get_settings(self) -> Dict[str, Any]:
        """Get all settings as dictionary"""
        return {
            "max_leads": self.MAX_LEADS,
            "category": self.CATEGORY,
            "score_threshold": self.SCORE_THRESHOLD,
            "headless": self.HEADLESS,
            "output_dir": self.OUTPUT_DIR
        }
    
    def print_settings(self):
        """Print current settings"""
        settings = self.get_settings()
        print("⚙️  Current Settings:")
        for key, value in settings.items():
            print(f"   {key}: {value}")

# Global config instance
config = Config()
