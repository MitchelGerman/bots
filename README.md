# 🤖 Advanced Automation Bot

A sophisticated automation bot built with Playwright, designed for task automation with advanced anti-detection capabilities.

## 🚀 Features

- **Advanced Anti-Detection**: Multiple techniques to avoid bot detection
- **Human-like Behavior**: Random delays, mouse movements, and typing patterns
- **Task Scheduling**: Run tasks automatically on schedule
- **Workflow Management**: Define and execute complex workflows
- **Stealth Mode**: Operates undetected with realistic browser fingerprints
- **Dashboard Interface**: Web-based control panel for monitoring

## 📁 Project Structure

```
bots/
├── FRONTEND/
│   └── dashboard.html                    # Web dashboard for bot control
├── BACKEND/
│   ├── bot.py                            # Main bot class with anti-detection
│   ├── passive_income_bot.py             # 💰 Passive income generation bot
│   ├── passive_income_scheduler.py       # Automated scheduler for income
│   ├── passive_income_config.json         # Income stream configuration
│   ├── earnings_dashboard.py             # View earnings statistics
│   ├── task_manager.py                   # Task scheduling and management
│   ├── config.json                       # Bot configuration
│   ├── requirements.txt                  # Python dependencies
│   └── .env.example                      # Environment variables template
├── .cursorrules                          # Project coding rules
└── README.md                             # This file
```

## 🛠️ Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd bots
   ```

2. **Install Python dependencies:**
   ```bash
   cd BACKEND
   pip3 install -r requirements.txt
   ```

3. **Install Playwright browsers:**
   ```bash
   python3 -m playwright install chromium
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

## ⚙️ Configuration

### Environment Variables (.env)

```env
HEADLESS=false              # Run browser in headless mode
DEFAULT_TIMEOUT=30000      # Default timeout in milliseconds
MIN_DELAY=1.0              # Minimum delay between actions
MAX_DELAY=3.0              # Maximum delay between actions
```

### Workflow Configuration (config.json)

Define your workflows in `BACKEND/config.json`:

```json
{
  "workflows": {
    "my_workflow": [
      {
        "type": "navigate",
        "url": "https://example.com"
      },
      {
        "type": "click",
        "selector": "#button-id"
      },
      {
        "type": "type",
        "selector": "#input-id",
        "text": "Your text here"
      }
    ]
  }
}
```

## 💰 Passive Income Bot

The passive income bot is designed to generate automated income through multiple streams while operating undetected.

### Income Streams Available

**Core Streams:**
1. **Affiliate Marketing** - Automate affiliate link visits and clicks
2. **Content Posting** - Post content to platforms for ad revenue
3. **Data Collection** - Collect and monetize data from websites
4. **Survey Completion** - Automatically complete surveys for rewards

**High-Earning Streams (NEW!):**
5. **Ad Clicking** - Click ads for revenue sharing
6. **Micro Tasks** - Complete tasks on MTurk, Clickworker, etc.
7. **Traffic Generation** - Generate traffic to monetized sites
8. **Email Verification** - Verify emails for rewards
9. **Video Watching** - Watch videos for ad revenue
10. **Search Engine** - Perform searches for revenue
11. **App Downloads** - Download apps for rewards
12. **Social Media Engagement** - Like, share, comment for revenue

**Total: 12 Income Streams!**

### Quick Start - Passive Income

1. **Configure your income streams:**
   ```bash
   cd BACKEND
   # Edit passive_income_config.json with your settings
   ```

2. **Run once to test:**
   ```bash
   python passive_income_bot.py
   ```

3. **Run automated scheduler (runs 24/7):**
   ```bash
   python passive_income_scheduler.py
   ```

4. **View earnings dashboard:**
   ```bash
   python earnings_dashboard.py
   ```

### Configuration Example

Edit `passive_income_config.json`:

```json
{
  "income_streams": {
    "affiliate": {
      "enabled": true,
      "affiliate_links": [
        {
          "url": "https://your-affiliate-link.com",
          "commission_per_visit": 0.01,
          "visits_per_link": 3
        }
      ]
    }
  },
  "schedule": {
    "run_interval_hours": 6,
    "run_times": ["09:00", "15:00", "21:00"]
  }
}
```

### Earnings Tracking

All earnings are automatically tracked in a SQLite database (`earnings.db`). View your stats:

```bash
python earnings_dashboard.py
```

This shows:
- Today's earnings by stream
- Weekly and monthly totals
- Projections based on current performance

## 🎯 Usage

### Basic Usage

```python
from bot import StealthBot
import asyncio

async def main():
    bot = StealthBot(headless=False)
    await bot.initialize()
    
    # Your tasks here
    await bot.navigate('https://example.com')
    await bot.human_like_click('#button-id')
    
    await bot.close()

asyncio.run(main())
```

### Running a Workflow

```python
from bot import StealthBot
import asyncio
import json

async def main():
    bot = StealthBot()
    await bot.initialize()
    
    # Load workflow from config
    with open('config.json', 'r') as f:
        config = json.load(f)
    
    workflow = config['workflows']['my_workflow']
    results = await bot.run_workflow(workflow)
    
    await bot.close()

asyncio.run(main())
```

### Scheduled Tasks

```python
from task_manager import TaskManager

manager = TaskManager()

# Schedule a task to run every hour
manager.schedule_task('my_workflow', 'every 60 minutes')

# Or at a specific time
manager.schedule_task('my_workflow', '14:30')

manager.start_scheduler()
```

## 🔒 Anti-Detection Features

The bot includes multiple anti-detection techniques:

- **WebDriver Detection Removal**: Removes navigator.webdriver property
- **Realistic User Agents**: Randomly selects from real browser user agents
- **Human-like Delays**: Random delays between actions
- **Mouse Movement Simulation**: Realistic mouse movements before clicks
- **Human Typing Speed**: Variable typing speed with delays
- **Random Scrolling**: Simulates human browsing behavior
- **Browser Fingerprint Spoofing**: Realistic browser characteristics

## 📊 Dashboard

Open `FRONTEND/dashboard.html` in your browser to:
- Monitor bot status
- View task completion statistics
- Control bot operations
- View activity logs

## 🎨 Task Types

Available task types in workflows:

- **navigate**: Navigate to a URL
- **click**: Click an element
- **type**: Type text into an input
- **wait**: Wait for a random duration
- **scroll**: Perform random scrolling
- **screenshot**: Take a screenshot
- **extract**: Extract data using JavaScript

## ⚠️ Important Notes

- Always test workflows in non-headless mode first
- Use reasonable delays to avoid overwhelming servers
- Respect website terms of service
- Use responsibly and ethically
- Keep your .env file secure and never commit it

## 🔧 Troubleshooting

**Browser doesn't launch:**
- Make sure Playwright browsers are installed: `playwright install chromium`

**Tasks fail:**
- Check selectors are correct
- Increase timeout values
- Test in non-headless mode to see what's happening

**Detection issues:**
- Adjust delay ranges in config
- Enable more anti-detection features
- Use proxies if needed

## 📝 License

This project is for educational and personal use.

## 🤝 Contributing

Feel free to customize and extend this bot for your specific needs.

---

**Built with ❤️ for automation**






