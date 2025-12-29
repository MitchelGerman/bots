#!/usr/bin/env python3
"""
Maximize Earnings Mode - Run all income streams aggressively for maximum revenue
"""

import asyncio
import json
import os
from passive_income_bot import PassiveIncomeBot
from passive_income_bot import (
    AffiliateMarketingStream, ContentPostingStream, 
    DataCollectionStream, SurveyCompletionStream
)
from high_earnings_streams import (
    AdClickStream, MicroTaskStream, TrafficGenerationStream,
    EmailVerificationStream, VideoWatchingStream, SearchEngineStream,
    AppDownloadStream, SocialMediaEngagementStream
)


async def maximize_earnings():
    """Run all income streams in maximize mode"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        💰 MAXIMIZE EARNINGS MODE - ACTIVATED 💰            ║
║                                                              ║
║  Running ALL income streams at MAXIMUM capacity              ║
║  This will generate the highest possible earnings            ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    # Check for enhanced config, fallback to regular
    config_file = 'passive_income_config_enhanced.json'
    if not os.path.exists(config_file):
        config_file = 'passive_income_config.json'
        print("⚠️  Using standard config. For maximum earnings, use passive_income_config_enhanced.json")
    
    if not os.path.exists(config_file):
        print("❌ Error: No config file found!")
        return
    
    bot = PassiveIncomeBot(headless=True)
    
    try:
        print("🚀 Initializing bot in MAXIMIZE mode...")
        await bot.initialize()
        print("✅ Bot initialized!")
        
        # Register ALL income streams
        print("\n📋 Registering ALL income streams...")
        bot.register_income_stream('affiliate', AffiliateMarketingStream())
        bot.register_income_stream('content', ContentPostingStream())
        bot.register_income_stream('data_collection', DataCollectionStream())
        bot.register_income_stream('surveys', SurveyCompletionStream())
        bot.register_income_stream('ad_clicks', AdClickStream())
        bot.register_income_stream('micro_tasks', MicroTaskStream())
        bot.register_income_stream('traffic_generation', TrafficGenerationStream())
        bot.register_income_stream('email_verification', EmailVerificationStream())
        bot.register_income_stream('video_watching', VideoWatchingStream())
        bot.register_income_stream('search_engine', SearchEngineStream())
        bot.register_income_stream('app_downloads', AppDownloadStream())
        bot.register_income_stream('social_engagement', SocialMediaEngagementStream())
        
        print(f"✅ Registered {len(bot.income_streams)} income streams!\n")
        
        # Load configuration
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        # Count enabled streams
        enabled = sum(1 for s in config['income_streams'].values() if s.get('enabled', False))
        print(f"🔥 Running {enabled} enabled income streams...\n")
        
        # Run all enabled income streams
        results = await bot.run_all_streams(config['income_streams'])
        
        # Calculate totals
        total_earnings = sum(r.get('earnings', 0) for r in results.values())
        total_tasks = sum(r.get('tasks_completed', 0) for r in results.values())
        
        # Print results
        print("\n" + "="*60)
        print("💰 MAXIMIZE EARNINGS - COMPLETE")
        print("="*60)
        print(f"\n📊 SUMMARY:")
        print(f"   Total Earnings: ${total_earnings:.2f}")
        print(f"   Total Tasks Completed: {total_tasks}")
        print(f"\n📈 BY STREAM:")
        
        for stream, result in results.items():
            if result.get('earnings', 0) > 0:
                print(f"   {stream:25s} ${result.get('earnings', 0):8.2f} ({result.get('tasks_completed', 0)} tasks)")
        
        # Print earnings report
        print("\n" + bot.get_earnings_report())
        
        # Projections
        if total_earnings > 0:
            hourly = total_earnings
            daily = hourly * 24
            weekly = daily * 7
            monthly = daily * 30
            
            print(f"""
📊 PROJECTED EARNINGS (if run continuously):
   Per Hour:  ${hourly:.2f}
   Per Day:   ${daily:.2f}
   Per Week:  ${weekly:.2f}
   Per Month: ${monthly:.2f}
   Per Year:  ${monthly * 12:.2f}
""")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await bot.close()


if __name__ == '__main__':
    asyncio.run(maximize_earnings())

