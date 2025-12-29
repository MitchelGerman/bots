"""
Automated Scheduler for Passive Income Bot
Runs income generation tasks on schedule
"""

import asyncio
import schedule
import time
from datetime import datetime
from passive_income_bot import PassiveIncomeBot, AffiliateMarketingStream, ContentPostingStream, DataCollectionStream, SurveyCompletionStream
import json
import os
from dotenv import load_dotenv

load_dotenv()


class PassiveIncomeScheduler:
    """Schedule and manage passive income generation"""
    
    def __init__(self):
        self.bot = None
        self.running = False
        self.config = None
        self.load_config()
        
    def load_config(self):
        """Load configuration"""
        try:
            with open('passive_income_config.json', 'r') as f:
                self.config = json.load(f)
        except FileNotFoundError:
            print("⚠️  Config file not found. Using defaults.")
            self.config = {"income_streams": {}, "schedule": {}}
            
    async def initialize_bot(self):
        """Initialize bot instance"""
        if not self.bot:
            headless = self.config.get('settings', {}).get('headless', True)
            self.bot = PassiveIncomeBot(headless=headless)
            await self.bot.initialize()
            
            # Register all income streams
            self.bot.register_income_stream('affiliate', AffiliateMarketingStream())
            self.bot.register_income_stream('content', ContentPostingStream())
            self.bot.register_income_stream('data_collection', DataCollectionStream())
            self.bot.register_income_stream('surveys', SurveyCompletionStream())
            
            # Register high-earning streams
            try:
                from high_earnings_streams import (
                    AdClickStream, MicroTaskStream, TrafficGenerationStream,
                    EmailVerificationStream, VideoWatchingStream, SearchEngineStream,
                    AppDownloadStream, SocialMediaEngagementStream
                )
                self.bot.register_income_stream('ad_clicks', AdClickStream())
                self.bot.register_income_stream('micro_tasks', MicroTaskStream())
                self.bot.register_income_stream('traffic_generation', TrafficGenerationStream())
                self.bot.register_income_stream('email_verification', EmailVerificationStream())
                self.bot.register_income_stream('video_watching', VideoWatchingStream())
                self.bot.register_income_stream('search_engine', SearchEngineStream())
                self.bot.register_income_stream('app_downloads', AppDownloadStream())
                self.bot.register_income_stream('social_engagement', SocialMediaEngagementStream())
            except ImportError:
                pass
            
    async def run_income_generation(self):
        """Run income generation cycle"""
        print(f"\n{'='*60}")
        print(f"🔄 Starting income generation cycle - {datetime.now()}")
        print(f"{'='*60}\n")
        
        try:
            await self.initialize_bot()
            
            results = await self.bot.run_all_streams(self.config['income_streams'])
            
            # Print results
            total_earnings = sum(r.get('earnings', 0) for r in results.values())
            print(f"\n💰 Total Earnings This Cycle: ${total_earnings:.2f}")
            
            # Print detailed report
            print("\n" + self.bot.get_earnings_report())
            
            # Close bot to free resources
            await self.bot.close()
            self.bot = None
            
        except Exception as e:
            print(f"❌ Error in income generation: {e}")
            import traceback
            traceback.print_exc()
            if self.bot:
                await self.bot.close()
                self.bot = None
                
    def setup_schedule(self):
        """Setup scheduled tasks"""
        schedule_config = self.config.get('schedule', {})
        
        # Interval-based scheduling
        if 'run_interval_hours' in schedule_config:
            interval = schedule_config['run_interval_hours']
            schedule.every(interval).hours.do(
                lambda: asyncio.run(self.run_income_generation())
            )
            print(f"✅ Scheduled to run every {interval} hours")
            
        # Time-based scheduling
        if 'run_times' in schedule_config:
            for time_str in schedule_config['run_times']:
                schedule.every().day.at(time_str).do(
                    lambda: asyncio.run(self.run_income_generation())
                )
                print(f"✅ Scheduled to run daily at {time_str}")
                
        # If no schedule, run once immediately
        if not schedule.jobs:
            print("⚠️  No schedule configured. Running once now...")
            asyncio.run(self.run_income_generation())
            
    def start(self):
        """Start the scheduler"""
        self.running = True
        self.setup_schedule()
        
        print("\n" + "="*60)
        print("🚀 PASSIVE INCOME SCHEDULER STARTED")
        print("="*60)
        print(f"⏰ Next run: {schedule.next_run() if schedule.jobs else 'N/A'}")
        print("Press Ctrl+C to stop\n")
        
        try:
            while self.running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            print("\n\n🛑 Stopping scheduler...")
            self.running = False
            
    def stop(self):
        """Stop the scheduler"""
        self.running = False
        if self.bot:
            asyncio.run(self.bot.close())


if __name__ == '__main__':
    scheduler = PassiveIncomeScheduler()
    scheduler.start()

