"""
Passive Income Bot - Automated income generation system
Multiple income streams with undetected automation
"""

import asyncio
import random
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from bot import StealthBot
from dotenv import load_dotenv
import sqlite3

load_dotenv()


class EarningsTracker:
    """Track and report earnings from all income streams"""
    
    def __init__(self, db_path: str = 'earnings.db'):
        self.db_path = db_path
        self.init_database()
        
    def init_database(self):
        """Initialize earnings database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS earnings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                income_stream TEXT NOT NULL,
                amount REAL NOT NULL,
                currency TEXT DEFAULT 'USD',
                description TEXT,
                status TEXT DEFAULT 'pending'
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS daily_stats (
                date TEXT PRIMARY KEY,
                total_earnings REAL DEFAULT 0,
                tasks_completed INTEGER DEFAULT 0,
                income_streams_active INTEGER DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
        
    def record_earning(self, income_stream: str, amount: float, 
                      currency: str = 'USD', description: str = '', 
                      status: str = 'completed'):
        """Record an earning"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO earnings (timestamp, income_stream, amount, currency, description, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (datetime.now().isoformat(), income_stream, amount, currency, description, status))
        
        # Update daily stats
        today = datetime.now().date().isoformat()
        cursor.execute('''
            INSERT OR REPLACE INTO daily_stats (date, total_earnings, tasks_completed, income_streams_active)
            VALUES (?, 
                COALESCE((SELECT total_earnings FROM daily_stats WHERE date = ?), 0) + ?,
                COALESCE((SELECT tasks_completed FROM daily_stats WHERE date = ?), 0) + 1,
                1
            )
        ''', (today, today, amount, today))
        
        conn.commit()
        conn.close()
        print(f"💰 Recorded earning: ${amount:.2f} from {income_stream}")
        
    def get_total_earnings(self, days: int = 30) -> float:
        """Get total earnings for last N days"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
        cursor.execute('''
            SELECT SUM(amount) FROM earnings 
            WHERE timestamp >= ? AND status = 'completed'
        ''', (cutoff_date,))
        
        result = cursor.fetchone()[0] or 0.0
        conn.close()
        return result
        
    def get_daily_report(self) -> Dict[str, Any]:
        """Get today's earnings report"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        today = datetime.now().date().isoformat()
        cursor.execute('''
            SELECT income_stream, SUM(amount) as total, COUNT(*) as count
            FROM earnings
            WHERE DATE(timestamp) = ? AND status = 'completed'
            GROUP BY income_stream
        ''', (today,))
        
        streams = {}
        for row in cursor.fetchall():
            streams[row[0]] = {'amount': row[1], 'count': row[2]}
            
        cursor.execute('''
            SELECT SUM(amount) FROM earnings
            WHERE DATE(timestamp) = ? AND status = 'completed'
        ''', (today,))
        
        total = cursor.fetchone()[0] or 0.0
        conn.close()
        
        return {
            'date': today,
            'total': total,
            'streams': streams
        }


class PassiveIncomeBot(StealthBot):
    """Main passive income bot with multiple income streams"""
    
    def __init__(self, headless: bool = True):
        super().__init__(headless)
        self.earnings_tracker = EarningsTracker()
        self.income_streams = {}
        self.running = False
        
    def register_income_stream(self, name: str, stream_module):
        """Register an income stream module"""
        self.income_streams[name] = stream_module
        print(f"✅ Registered income stream: {name}")
        
    async def run_income_stream(self, stream_name: str, config: Dict[str, Any]) -> Dict[str, Any]:
        """Run a specific income stream"""
        if stream_name not in self.income_streams:
            raise ValueError(f"Income stream '{stream_name}' not registered")
            
        stream = self.income_streams[stream_name]
        print(f"🚀 Starting income stream: {stream_name}")
        
        try:
            result = await stream.execute(self, config)
            
            # Record earnings if any
            if result.get('earnings', 0) > 0:
                self.earnings_tracker.record_earning(
                    income_stream=stream_name,
                    amount=result['earnings'],
                    description=result.get('description', '')
                )
                
            return result
            
        except Exception as e:
            print(f"❌ Error in income stream {stream_name}: {e}")
            return {'success': False, 'error': str(e), 'earnings': 0}
            
    async def run_all_streams(self, config: Dict[str, Any]):
        """Run all registered income streams"""
        results = {}
        
        for stream_name, stream_config in config.items():
            if stream_config.get('enabled', False):
                await self.human_like_delay(2, 5)  # Delay between streams
                result = await self.run_income_stream(stream_name, stream_config)
                results[stream_name] = result
            else:
                print(f"⏭️  Skipping disabled stream: {stream_name}")
                
        return results
        
    def get_earnings_report(self) -> str:
        """Get formatted earnings report"""
        report = self.earnings_tracker.get_daily_report()
        
        report_text = f"""
╔════════════════════════════════════════╗
║     PASSIVE INCOME BOT - REPORT        ║
╠════════════════════════════════════════╣
║ Date: {report['date']}
║ Total Today: ${report['total']:.2f}
╠════════════════════════════════════════╣
"""
        
        for stream, data in report['streams'].items():
            report_text += f"║ {stream}: ${data['amount']:.2f} ({data['count']} tasks)\n"
            
        report_text += "╚════════════════════════════════════════╝\n"
        
        total_30_days = self.earnings_tracker.get_total_earnings(30)
        report_text += f"\n📊 Total Last 30 Days: ${total_30_days:.2f}\n"
        
        return report_text


class AffiliateMarketingStream:
    """Affiliate marketing automation - click links, generate traffic"""
    
    async def execute(self, bot: PassiveIncomeBot, config: Dict[str, Any]) -> Dict[str, Any]:
        """Execute affiliate marketing tasks"""
        earnings = 0.0
        tasks_completed = 0
        
        try:
            affiliate_links = config.get('affiliate_links', [])
            visits_per_link = config.get('visits_per_link', 1)
            
            for link_data in affiliate_links:
                url = link_data.get('url')
                commission = link_data.get('commission_per_visit', 0.01)
                
                if not url:
                    continue
                    
                for _ in range(visits_per_link):
                    await bot.navigate(url)
                    await bot.random_scroll(random.randint(2, 5))
                    await bot.human_like_delay(3, 8)  # Stay on page
                    
                    # Click through if configured
                    if link_data.get('click_through'):
                        await bot.human_like_click(link_data['click_through'])
                        await bot.human_like_delay(2, 4)
                    
                    earnings += commission
                    tasks_completed += 1
                    
                    # Random delay between visits
                    await bot.human_like_delay(5, 15)
                    
            return {
                'success': True,
                'earnings': earnings,
                'tasks_completed': tasks_completed,
                'description': f'Affiliate visits: {tasks_completed}'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e), 'earnings': earnings}


class ContentPostingStream:
    """Automated content posting for ad revenue"""
    
    async def execute(self, bot: PassiveIncomeBot, config: Dict[str, Any]) -> Dict[str, Any]:
        """Post content to generate ad revenue"""
        earnings = 0.0
        posts_completed = 0
        
        try:
            platforms = config.get('platforms', [])
            
            for platform_config in platforms:
                platform = platform_config.get('name')
                url = platform_config.get('url')
                login_required = platform_config.get('login_required', False)
                
                if not url:
                    continue
                    
                await bot.navigate(url)
                await bot.human_like_delay(2, 4)
                
                # Login if required
                if login_required:
                    username = platform_config.get('username')
                    password = platform_config.get('password')
                    
                    if username and password:
                        # Find and fill login form (adjust selectors as needed)
                        await bot.human_like_type('input[type="email"], input[name="username"]', username)
                        await bot.human_like_delay(0.5, 1.5)
                        await bot.human_like_type('input[type="password"]', password)
                        await bot.human_like_delay(0.5, 1.5)
                        await bot.human_like_click('button[type="submit"], button:has-text("Log in")')
                        await bot.human_like_delay(3, 5)
                
                # Post content
                content = platform_config.get('content', {})
                if content.get('text'):
                    text_selector = content.get('text_selector', 'textarea, [contenteditable="true"]')
                    await bot.human_like_click(text_selector)
                    await bot.human_like_delay(0.5, 1.0)
                    await bot.human_like_type(text_selector, content['text'])
                    await bot.human_like_delay(1, 2)
                    
                # Submit post
                submit_selector = content.get('submit_selector', 'button:has-text("Post"), button[type="submit"]')
                await bot.human_like_click(submit_selector)
                await bot.human_like_delay(2, 4)
                
                earnings += platform_config.get('earnings_per_post', 0.05)
                posts_completed += 1
                
                await bot.human_like_delay(10, 20)  # Delay between platforms
                
            return {
                'success': True,
                'earnings': earnings,
                'tasks_completed': posts_completed,
                'description': f'Content posts: {posts_completed}'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e), 'earnings': earnings}


class DataCollectionStream:
    """Collect and sell data (prices, trends, etc.)"""
    
    async def execute(self, bot: PassiveIncomeBot, config: Dict[str, Any]) -> Dict[str, Any]:
        """Collect data from websites"""
        earnings = 0.0
        data_points = 0
        
        try:
            collection_tasks = config.get('collection_tasks', [])
            
            for task in collection_tasks:
                url = task.get('url')
                selectors = task.get('selectors', {})
                value_per_data_point = task.get('value_per_point', 0.01)
                
                if not url:
                    continue
                    
                await bot.navigate(url)
                await bot.human_like_delay(2, 4)
                await bot.random_scroll(2)
                
                # Extract data
                extracted_data = {}
                for key, selector in selectors.items():
                    try:
                        value = await bot.page.evaluate(f'''
                            () => {{
                                const el = document.querySelector("{selector}");
                                return el ? el.textContent.trim() : null;
                            }}
                        ''')
                        if value:
                            extracted_data[key] = value
                            data_points += 1
                    except:
                        continue
                
                # Save data (you can extend this to save to database/API)
                if extracted_data:
                    # Here you would typically send to your data buyer API
                    earnings += data_points * value_per_data_point
                    
                await bot.human_like_delay(5, 10)
                
            return {
                'success': True,
                'earnings': earnings,
                'tasks_completed': data_points,
                'description': f'Data points collected: {data_points}',
                'data': extracted_data if 'extracted_data' in locals() else {}
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e), 'earnings': earnings}


class SurveyCompletionStream:
    """Complete surveys for rewards"""
    
    async def execute(self, bot: PassiveIncomeBot, config: Dict[str, Any]) -> Dict[str, Any]:
        """Complete surveys automatically"""
        earnings = 0.0
        surveys_completed = 0
        
        try:
            survey_sites = config.get('survey_sites', [])
            
            for site in survey_sites:
                url = site.get('url')
                reward = site.get('reward_per_survey', 0.50)
                
                if not url:
                    continue
                    
                await bot.navigate(url)
                await bot.human_like_delay(2, 4)
                
                # Auto-fill survey (this is a template - customize per site)
                # Most surveys have similar patterns
                try:
                    # Find and click start button
                    await bot.human_like_click('button:has-text("Start"), button:has-text("Begin"), a:has-text("Start Survey")')
                    await bot.human_like_delay(2, 4)
                    
                    # Answer questions (simplified - needs customization)
                    # This would need to be customized per survey site
                    question_count = random.randint(5, 15)
                    
                    for i in range(question_count):
                        # Random answer selection
                        await bot.random_scroll(1)
                        await bot.human_like_delay(1, 2)
                        
                        # Click random option (customize based on survey structure)
                        options = await bot.page.query_selector_all('input[type="radio"], input[type="checkbox"]')
                        if options:
                            random_option = random.choice(options)
                            await random_option.click()
                            await bot.human_like_delay(0.5, 1.5)
                            
                        # Next button
                        await bot.human_like_click('button:has-text("Next"), button:has-text("Continue")')
                        await bot.human_like_delay(2, 4)
                    
                    # Submit
                    await bot.human_like_click('button:has-text("Submit"), button:has-text("Finish")')
                    await bot.human_like_delay(3, 5)
                    
                    earnings += reward
                    surveys_completed += 1
                    
                except Exception as e:
                    print(f"Survey completion error: {e}")
                    continue
                    
                await bot.human_like_delay(10, 20)
                
            return {
                'success': True,
                'earnings': earnings,
                'tasks_completed': surveys_completed,
                'description': f'Surveys completed: {surveys_completed}'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e), 'earnings': earnings}


async def main():
    """Main execution - run passive income bot"""
    # Check if config exists
    if not os.path.exists('passive_income_config.json'):
        print("❌ Error: passive_income_config.json not found!")
        print("   Please create and configure the config file first.")
        return
    
    # Try headless first (more stable), set to False to see browser
    bot = PassiveIncomeBot(headless=True)  # Set to False to see browser window
    
    try:
        print("🚀 Initializing bot...")
        await bot.initialize()
        print("✅ Bot initialized successfully!")
        
        # Register income streams
        bot.register_income_stream('affiliate', AffiliateMarketingStream())
        bot.register_income_stream('content', ContentPostingStream())
        bot.register_income_stream('data_collection', DataCollectionStream())
        bot.register_income_stream('surveys', SurveyCompletionStream())
        
        # Register high-earning streams
        try:
            from high_earnings_streams import (
                AdClickStream, MicroTaskStream, TrafficGenerationStream,
                EmailVerificationStream, VideoWatchingStream, SearchEngineStream,
                AppDownloadStream, SocialMediaEngagementStream
            )
            bot.register_income_stream('ad_clicks', AdClickStream())
            bot.register_income_stream('micro_tasks', MicroTaskStream())
            bot.register_income_stream('traffic_generation', TrafficGenerationStream())
            bot.register_income_stream('email_verification', EmailVerificationStream())
            bot.register_income_stream('video_watching', VideoWatchingStream())
            bot.register_income_stream('search_engine', SearchEngineStream())
            bot.register_income_stream('app_downloads', AppDownloadStream())
            bot.register_income_stream('social_engagement', SocialMediaEngagementStream())
        except ImportError:
            print("⚠️  High-earning streams not available")
        
        # Load configuration
        with open('passive_income_config.json', 'r') as f:
            config = json.load(f)
        
        # Run all enabled income streams
        results = await bot.run_all_streams(config['income_streams'])
        
        # Print results
        print("\n" + "="*50)
        print("INCOME GENERATION COMPLETE")
        print("="*50)
        for stream, result in results.items():
            print(f"{stream}: ${result.get('earnings', 0):.2f} - {result.get('description', '')}")
        
        # Print earnings report
        print("\n" + bot.get_earnings_report())
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await bot.close()


if __name__ == '__main__':
    asyncio.run(main())

