# 🤖 AI Lead Generation Agent

An AI-powered agent that automatically scrapes leads from Bark.com, evaluates them using LLM based on an Ideal Customer Profile, and generates personalized outreach messages.

## 🏗️ Architecture

```
Bark Website (Leads)
        ↓
Playwright Scraper
        ↓
Structured Data (title, desc, budget, location)
        ↓
LLM Evaluator (score 0–1)
        ↓
Filter (score > 0.8)
        ↓
LLM Pitch Generator
        ↓
Final Output (JSON + Pitch)
```

## 📁 Project Structure

```
ai_agent/
│
├── scraper/
│   └── bark_scraper.py      # Playwright-based Bark.com scraper
│
├── ai/
│   ├── evaluator.py         # LLM-based lead evaluation
│   └── pitch_generator.py   # Personalized pitch generation
│
├── utils/
│   └── config.py           # Configuration management
│
├── main.py                 # Main orchestrator
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## ⚙️ Requirements

- Python 3.8+
- Playwright
- OpenAI API key
- Bark.com account

## 🚀 Quick Setup

### 1. Clone/Download the Project

```bash
cd ai_agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Playwright Browsers

```bash
playwright install
```

### 4. Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your credentials
# BARK_EMAIL=your-email@example.com
# BARK_PASSWORD=your-password
# OPENAI_API_KEY=your-openai-api-key
```

### 5. Run the Agent

```bash
python main.py
```

## 🔥 How It Works

### Step 1: Lead Scraping
- Uses Playwright to automate Bark.com browsing
- Extracts lead data: title, description, budget, location
- Handles login and navigation automatically

### Step 2: AI Evaluation
- Each lead is evaluated by GPT-3.5-turbo
- Scores leads 0.0 to 1.0 based on:
  - High-value projects (budget > $2000)
  - Web Development / AI / Software related
  - Clear requirements
  - Serious buyer intent

### Step 3: Lead Filtering
- Only leads with score > 0.8 are processed
- Configurable threshold via environment variables

### Step 4: Pitch Generation
- Personalized 3-paragraph pitches
- References at least 2 specific details from the lead
- Professional and human-sounding tone

## 📊 Output Format

```json
[
  {
    "title": "Web Design",
    "score": 0.92,
    "reason": "High-value web development project with clear requirements",
    "pitch": "Hello Lyndsay, I noticed you need...",
    "original_data": {
      "title": "Web Design",
      "description": "Make changes to my website...",
      "budget": "unknown",
      "location": "UK"
    }
  }
]
```

## 🎯 Example Usage

```python
import asyncio
from main import AIAgent

async def run_agent():
    agent = AIAgent()
    
    results = await agent.run_lead_pipeline(
        email="your-email@example.com",
        password="your-password",
        category="web-development",
        max_leads=10,
        score_threshold=0.8
    )
    
    print(f"Found {len(results)} high-quality leads")

asyncio.run(run_agent())
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `BARK_EMAIL` | Your Bark.com email | Required |
| `BARK_PASSWORD` | Your Bark.com password | Required |
| `OPENAI_API_KEY` | OpenAI API key | Required |
| `SCORE_THRESHOLD` | Minimum lead score | 0.8 |
| `MAX_LEADS` | Maximum leads to scrape | 10 |
| `CATEGORY` | Category to scrape | web-development |
| `HEADLESS` | Run browser in headless mode | false |

### Custom Categories

You can scrape different categories by changing the `CATEGORY` environment variable:

- `web-development`
- `mobile-app-development`
- `graphic-design`
- `digital-marketing`
- And more...

## 🎥 Demo Features

The agent provides real-time feedback:

- ✅ Login status
- 🔍 Lead discovery progress
- 📊 Individual lead scores
- 🎉 High-quality lead notifications
- 💾 Automatic result saving
- 📈 Final summary statistics

## 🧪 Testing

Run individual components:

```bash
# Test scraper
python scraper/bark_scraper.py

# Test evaluator
python ai/evaluator.py

# Test pitch generator
python ai/pitch_generator.py
```

## 🛠️ Troubleshooting

### Common Issues

1. **Login Failed**
   - Check your Bark.com credentials
   - Ensure 2FA is disabled or handled

2. **No Leads Found**
   - Try a different category
   - Check if you're logged in properly

3. **OpenAI API Errors**
   - Verify your API key is valid
   - Check your API quota

4. **Browser Issues**
   - Run `playwright install` to update browsers
   - Try with `HEADLESS=false` for debugging

### Debug Mode

Set `HEADLESS=false` in your `.env` file to see the browser automation in action.

## 🔥 Bonus Features

- **Colored Output**: High-quality leads are highlighted
- **JSON Export**: Results saved to timestamped files
- **Progress Tracking**: Real-time pipeline status
- **Error Handling**: Graceful failure recovery
- **Configurable**: All settings customizable

## 📈 Scaling Up

To process more leads:

1. Increase `MAX_LEADS` environment variable
2. Adjust `SCORE_THRESHOLD` for more/less strict filtering
3. Run multiple instances with different categories
4. Implement rate limiting for large-scale scraping

## 🤝 Contributing

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is for educational purposes. Please respect Bark.com's terms of service and use responsibly.

## 🎓 Learning Objectives

This project demonstrates:
- Web scraping with Playwright
- LLM integration for business logic
- Async Python programming
- Modular architecture design
- Environment variable management
- Error handling and logging

---

**🔥 Built for rapid PoC development and learning!**
