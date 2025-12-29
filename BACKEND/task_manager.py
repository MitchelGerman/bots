"""
Task Manager for scheduling and managing automated tasks
"""

import asyncio
import schedule
import time
from datetime import datetime
from bot import StealthBot
import json
import os


class TaskManager:
    """Manages scheduled tasks and workflows"""
    
    def __init__(self):
        self.bot = None
        self.tasks = []
        self.running = False
        
    async def initialize_bot(self):
        """Initialize the bot instance"""
        self.bot = StealthBot(headless=os.getenv('HEADLESS', 'false').lower() == 'true')
        await self.bot.initialize()
        
    async def execute_scheduled_task(self, workflow_name: str):
        """Execute a scheduled workflow"""
        try:
            if not self.bot:
                await self.initialize_bot()
                
            # Load workflow from config
            with open('config.json', 'r') as f:
                config = json.load(f)
                
            workflow = config['workflows'].get(workflow_name, [])
            
            if workflow:
                print(f"[{datetime.now()}] Executing workflow: {workflow_name}")
                results = await self.bot.run_workflow(workflow)
                print(f"[{datetime.now()}] Workflow completed. Results: {len(results)} items")
                return results
            else:
                print(f"Workflow '{workflow_name}' not found in config")
                
        except Exception as e:
            print(f"Error executing task: {e}")
            
    def schedule_task(self, workflow_name: str, schedule_time: str):
        """Schedule a task to run at specific times"""
        # schedule_time format: "HH:MM" or "every X minutes"
        if schedule_time.startswith('every'):
            # Parse "every X minutes/hours"
            parts = schedule_time.split()
            if len(parts) >= 3:
                interval = int(parts[1])
                unit = parts[2]
                
                if unit.startswith('minute'):
                    schedule.every(interval).minutes.do(
                        lambda: asyncio.run(self.execute_scheduled_task(workflow_name))
                    )
                elif unit.startswith('hour'):
                    schedule.every(interval).hours.do(
                        lambda: asyncio.run(self.execute_scheduled_task(workflow_name))
                    )
        else:
            # Specific time
            schedule.every().day.at(schedule_time).do(
                lambda: asyncio.run(self.execute_scheduled_task(workflow_name))
            )
            
    def start_scheduler(self):
        """Start the task scheduler"""
        self.running = True
        print("Task scheduler started...")
        
        while self.running:
            schedule.run_pending()
            time.sleep(1)
            
    def stop_scheduler(self):
        """Stop the task scheduler"""
        self.running = False
        if self.bot:
            asyncio.run(self.bot.close())


if __name__ == '__main__':
    manager = TaskManager()
    
    # Example: Schedule a task to run every hour
    manager.schedule_task('example_workflow', 'every 60 minutes')
    
    try:
        manager.start_scheduler()
    except KeyboardInterrupt:
        print("\nStopping scheduler...")
        manager.stop_scheduler()






