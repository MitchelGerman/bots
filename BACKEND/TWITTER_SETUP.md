# 🐦 Twitter Account Setup Guide

## Option 1: Automated Account Creation (Easiest)

Run the automated script:

```bash
cd /Users/jordangerman/bots/BACKEND
python3 create_twitter_account.py
```

The script will:
1. Ask for your email and password
2. Automatically fill out the Twitter signup form
3. Handle most of the process
4. Pause for phone verification (you'll need to enter this manually)
5. Save credentials to config automatically

**Note:** Twitter requires phone verification, so you'll need to:
- Enter your phone number when prompted
- Enter the verification code sent to your phone

## Option 2: Manual Setup in Nano

If you already have a Twitter account or want to add credentials manually:

```bash
cd /Users/jordangerman/bots/BACKEND
./setup_twitter_credentials.sh
```

Or directly:
```bash
cd /Users/jordangerman/bots/BACKEND
nano passive_income_config_enhanced.json
```

### What to Edit in Nano:

1. Press `Ctrl + W` to search
2. Type: `YOUR_TWITTER_USERNAME_HERE`
3. Replace with your actual Twitter username
4. Search again: `YOUR_TWITTER_PASSWORD_HERE`
5. Replace with your actual Twitter password

### Nano Commands:
- `Ctrl + W` - Search
- `Ctrl + O` - Save (then press Enter)
- `Ctrl + X` - Exit
- Arrow keys - Navigate

## Location in Config File

The Twitter credentials are in the `social_engagement` section:

```json
"social_engagement": {
  "platforms": [
    {
      "url": "https://twitter.com",
      "username": "YOUR_TWITTER_USERNAME_HERE",
      "password": "YOUR_TWITTER_PASSWORD_HERE"
    }
  ]
}
```

## After Setup

Once credentials are added, the bot will:
- Log into Twitter automatically
- Like posts (100 engagements per run)
- Generate $0.02 per engagement
- Run on schedule for passive income

## Troubleshooting

**Can't create account?**
- Twitter may require phone verification
- Use a real email address
- Password must be 8+ characters
- May need to complete CAPTCHA manually

**Credentials not working?**
- Make sure username doesn't include @
- Check password is correct
- Twitter may require 2FA - disable it for bot use

---

**Ready to start earning with Twitter! 🚀💰**

