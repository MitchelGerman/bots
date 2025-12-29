# 🚀 Quick Start Guide - Passive Income Bot

## Step 1: Install Dependencies

```bash
cd BACKEND
pip3 install -r requirements.txt
python3 -m playwright install chromium
```

## Step 2: Configure Your Income Streams

Edit `passive_income_config.json` and add your:

- **Affiliate Links** - Add your affiliate URLs
- **Content Platforms** - Add login credentials and content
- **Data Collection Sites** - Add URLs and selectors
- **Survey Sites** - Add survey platform URLs

## Step 3: Test Run (Optional)

Test a single run first:

```bash
python3 passive_income_bot.py
```

This runs all enabled income streams once.

## Step 4: Start Automated Scheduler

Run the scheduler to generate income 24/7:

```bash
python3 start_passive_income.py
```

Or use the scheduler directly:

```bash
python3 passive_income_scheduler.py
```

## Step 5: Monitor Earnings

View your earnings dashboard:

```bash
python3 earnings_dashboard.py
```

## 💡 Income Stream Ideas

### Affiliate Marketing
- Amazon affiliate links
- ClickBank products
- Commission-based services
- CPA offers

### Content Posting
- Reddit posts (with valuable content)
- Forum posts
- Blog comments
- Social media updates

### Data Collection
- Price monitoring
- Stock data
- Weather data
- News aggregation

### Surveys
- Swagbucks
- Survey Junkie
- InboxDollars
- PrizeRebel

## ⚙️ Configuration Tips

1. **Start Small**: Enable one stream at a time to test
2. **Set Realistic Delays**: Don't make actions too fast
3. **Use Headless Mode**: Set `"headless": true` for production
4. **Schedule Wisely**: Don't run too frequently (every 6+ hours recommended)

## 🔒 Safety

- Always respect website terms of service
- Use reasonable delays between actions
- Don't abuse any platform
- Test thoroughly before going live

## 📊 Expected Earnings

Earnings vary by:
- Income stream type
- Number of tasks completed
- Commission rates
- Platform policies

Start conservatively and scale up as you see results.

---

**Ready to make money while you sleep? Configure and run!** 💰

