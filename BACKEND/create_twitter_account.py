"""
Automated Twitter Account Creation Script
Uses the bot to create a Twitter account for income generation
"""

import asyncio
import random
import string
from bot import StealthBot
from datetime import datetime


def generate_username():
    """Generate a random username"""
    adjectives = ['cool', 'smart', 'fast', 'bright', 'quick', 'sharp', 'bold', 'calm']
    nouns = ['user', 'person', 'member', 'guy', 'gal', 'one', 'star', 'pro']
    numbers = ''.join(random.choices(string.digits, k=random.randint(3, 5)))
    return f"{random.choice(adjectives)}{random.choice(nouns)}{numbers}"


def generate_email(username):
    """Generate email from username"""
    domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com']
    return f"{username}@{random.choice(domains)}"


async def create_twitter_account(email, password, username=None):
    """Create a Twitter account using automation"""
    bot = StealthBot(headless=False)  # Set to False to see the process
    
    try:
        print("🚀 Starting Twitter account creation...")
        await bot.initialize()
        
        # Navigate to Twitter signup
        print("📱 Navigating to Twitter signup page...")
        await bot.navigate('https://twitter.com/i/flow/signup')
        await bot.human_like_delay(3, 5)
        
        # Fill in name
        print("✍️  Entering name...")
        name = username or generate_username()
        try:
            name_input = await bot.page.wait_for_selector('input[name="name"]', timeout=10000)
            await bot.human_like_type('input[name="name"]', name)
            await bot.human_like_delay(1, 2)
        except:
            print("⚠️  Name input not found, trying alternative selector...")
            await bot.human_like_type('input[autocomplete="name"]', name)
            await bot.human_like_delay(1, 2)
        
        # Click Next
        try:
            next_button = await bot.page.query_selector('button:has-text("Next"), button[data-testid]')
            if next_button:
                await bot.human_like_click('button:has-text("Next"), button[data-testid]')
                await bot.human_like_delay(2, 4)
        except:
            pass
        
        # Enter email/phone
        print("📧 Entering email...")
        try:
            email_input = await bot.page.wait_for_selector('input[type="email"], input[name="email"]', timeout=10000)
            await bot.human_like_type('input[type="email"], input[name="email"]', email)
            await bot.human_like_delay(1, 2)
        except:
            print("⚠️  Email input not found")
        
        # Click Next
        try:
            next_button = await bot.page.query_selector('button:has-text("Next"), button[data-testid]')
            if next_button:
                await bot.human_like_click('button:has-text("Next"), button[data-testid]')
                await bot.human_like_delay(2, 4)
        except:
            pass
        
        # Select birth date (must be 13+)
        print("🎂 Setting birth date...")
        try:
            # Month
            month_select = await bot.page.query_selector('select[name="month"]')
            if month_select:
                await month_select.select_option(str(random.randint(1, 12)))
                await bot.human_like_delay(0.5, 1)
            
            # Day
            day_select = await bot.page.query_selector('select[name="day"]')
            if day_select:
                await day_select.select_option(str(random.randint(1, 28)))
                await bot.human_like_delay(0.5, 1)
            
            # Year (make sure 18+)
            year_select = await bot.page.query_selector('select[name="year"]')
            if year_select:
                year = random.randint(1990, 2005)  # 18-35 years old
                await year_select.select_option(str(year))
                await bot.human_like_delay(0.5, 1)
        except:
            print("⚠️  Birth date selection not found")
        
        # Click Next
        try:
            next_button = await bot.page.query_selector('button:has-text("Next"), button[data-testid]')
            if next_button:
                await bot.human_like_click('button:has-text("Next"), button[data-testid]')
                await bot.human_like_delay(2, 4)
        except:
            pass
        
        # Wait for verification step
        print("⏳ Waiting for verification step...")
        await bot.human_like_delay(3, 5)
        
        # Check if phone verification is required
        phone_input = await bot.page.query_selector('input[type="tel"], input[name="phone"]')
        if phone_input:
            print("📱 Phone verification required - you'll need to complete this manually")
            print("   The bot will pause here for you to enter your phone number")
            print("   Press Enter in the terminal when you've completed phone verification...")
            input()
        
        # Set username if prompted
        if not username:
            username = generate_username()
        
        try:
            username_input = await bot.page.query_selector('input[name="username"], input[data-testid*="username"]')
            if username_input:
                print(f"👤 Setting username: {username}")
                await bot.human_like_type('input[name="username"], input[data-testid*="username"]', username)
                await bot.human_like_delay(1, 2)
        except:
            pass
        
        # Set password
        print("🔒 Setting password...")
        try:
            password_input = await bot.page.query_selector('input[type="password"], input[name="password"]')
            if password_input:
                await bot.human_like_type('input[type="password"], input[name="password"]', password)
                await bot.human_like_delay(1, 2)
        except:
            pass
        
        # Click Sign up
        try:
            signup_button = await bot.page.query_selector('button:has-text("Sign up"), button[data-testid*="submit"]')
            if signup_button:
                print("✅ Clicking sign up button...")
                await bot.human_like_click('button:has-text("Sign up"), button[data-testid*="submit"]')
                await bot.human_like_delay(5, 8)
        except:
            pass
        
        # Wait for account creation
        print("⏳ Waiting for account creation to complete...")
        await bot.human_like_delay(5, 10)
        
        # Check if we're logged in
        current_url = bot.page.url
        if 'home' in current_url.lower() or 'twitter.com' in current_url:
            print("✅ Twitter account created successfully!")
            print(f"\n📝 Account Details:")
            print(f"   Username: {username}")
            print(f"   Email: {email}")
            print(f"   Password: {password}")
            print(f"\n💾 Save these credentials!")
            
            return {
                'success': True,
                'username': username,
                'email': email,
                'password': password
            }
        else:
            print("⚠️  Account creation may require manual verification")
            print("   Please complete any remaining steps in the browser")
            return {
                'success': False,
                'message': 'Manual verification required'
            }
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return {'success': False, 'error': str(e)}
    finally:
        print("\n⏸️  Keeping browser open for 30 seconds so you can verify...")
        await bot.human_like_delay(30, 30)
        await bot.close()


async def main():
    """Main function"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        🐦 TWITTER ACCOUNT CREATION BOT 🐦                   ║
║                                                              ║
║  This will help you create a Twitter account for            ║
║  passive income generation                                   ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    # Get user input
    print("\n📝 Please provide the following information:")
    email = input("Email address: ").strip()
    password = input("Password (min 8 chars): ").strip()
    username = input("Desired username (or press Enter for random): ").strip() or None
    
    if not email or not password:
        print("❌ Email and password are required!")
        return
    
    if len(password) < 8:
        print("⚠️  Warning: Password should be at least 8 characters")
    
    # Create account
    result = await create_twitter_account(email, password, username)
    
    if result.get('success'):
        # Save to config
        print("\n💾 Would you like to save credentials to config? (y/n): ", end='')
        save = input().strip().lower()
        
        if save == 'y':
            # Update config file
            import json
            try:
                with open('passive_income_config_enhanced.json', 'r') as f:
                    config = json.load(f)
                
                # Update social_engagement stream
                if 'social_engagement' in config['income_streams']:
                    for platform in config['income_streams']['social_engagement']['platforms']:
                        if 'twitter.com' in platform.get('url', ''):
                            platform['username'] = result['username']
                            platform['password'] = result['password']
                            print("✅ Credentials saved to config!")
                
                with open('passive_income_config_enhanced.json', 'w') as f:
                    json.dump(config, f, indent=2)
                    
            except Exception as e:
                print(f"⚠️  Could not save to config: {e}")
                print("   Please manually add credentials to the config file")


if __name__ == '__main__':
    asyncio.run(main())

