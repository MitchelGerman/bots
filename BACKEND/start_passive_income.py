#!/usr/bin/env python3
"""
Quick Start Script for Passive Income Bot
Run this to start generating passive income automatically
"""

import asyncio
import sys
import os
from passive_income_scheduler import PassiveIncomeScheduler


def main():
    """Main entry point"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║           💰 PASSIVE INCOME BOT - STARTING UP 💰            ║
║                                                              ║
║  This bot will generate income automatically while you      ║
║  sleep. Configure your income streams in:                    ║
║  passive_income_config.json                                 ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    # Check if config exists
    if not os.path.exists('passive_income_config.json'):
        print("⚠️  Configuration file not found!")
        print("   Creating default config...")
        # You could create a default config here if needed
        print("   Please edit passive_income_config.json and add your income streams.")
        return
    
    # Start scheduler
    scheduler = PassiveIncomeScheduler()
    
    try:
        scheduler.start()
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down...")
        scheduler.stop()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()

