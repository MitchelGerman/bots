"""
Quick Start Script - Easy way to get started with the bot
"""

import asyncio
import sys
import os
from bot import StealthBot
import json


async def interactive_setup():
    """Interactive setup for first-time users"""
    print("🤖 Automation Bot - Quick Start")
    print("=" * 50)
    
    # Check if config exists
    if not os.path.exists('config.json'):
        print("⚠️  config.json not found. Using default configuration.")
    
    print("\n1. Testing bot initialization...")
    bot = StealthBot(headless=False)
    
    try:
        await bot.initialize()
        print("✅ Bot initialized successfully!")
        
        print("\n2. Ready to configure your workflow.")
        print("   Edit config.json to add your tasks, or")
        print("   provide the steps you want to automate.")
        
        print("\n3. Bot is ready. Waiting for your instructions...")
        print("   (Press Ctrl+C to exit)")
        
        # Keep bot running
        while True:
            await asyncio.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down bot...")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    finally:
        await bot.close()


if __name__ == '__main__':
    print("\n🚀 Starting bot...\n")
    asyncio.run(interactive_setup())






