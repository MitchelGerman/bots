# 🚀 How to Run the Passive Income Bot

## Important: Always run from the BACKEND directory!

The bot files are in the `BACKEND` folder, so you need to be in that directory when running commands.

## Quick Commands

### Option 1: Change directory first
```bash
cd /Users/jordangerman/bots/BACKEND
python3 passive_income_bot.py
```

### Option 2: Run from anywhere
```bash
cd /Users/jordangerman/bots/BACKEND && python3 passive_income_bot.py
```

## Available Commands

### Run bot once (test run)
```bash
cd /Users/jordangerman/bots/BACKEND
python3 passive_income_bot.py
```

### Start automated scheduler (runs 24/7)
```bash
cd /Users/jordangerman/bots/BACKEND
python3 start_passive_income.py
```

### View earnings dashboard
```bash
cd /Users/jordangerman/bots/BACKEND
python3 earnings_dashboard.py
```

### Test bot (simple test)
```bash
cd /Users/jordangerman/bots/BACKEND
python3 test_bot.py
```

## Notes

- Use `python3` (not `python`) on macOS
- Use `pip3` (not `pip`) for installing packages
- Bot runs in headless mode by default (no browser window)
- To see the browser, change `headless=True` to `headless=False` in the code

## Current Status

✅ Bot is working!
✅ Generated $0.09 in test run
✅ All income streams registered

