"""
Advanced Automation Bot with Anti-Detection Features
Built for task automation and efficiency
"""

import asyncio
import random
import time
from typing import Optional, Dict, Any, List
from playwright.async_api import async_playwright, Browser, BrowserContext, Page
import json
import os
from dotenv import load_dotenv

load_dotenv()


class StealthBot:
    """Advanced bot with anti-detection capabilities"""
    
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.playwright = None
        
    async def initialize(self):
        """Initialize browser with stealth settings"""
        try:
            self.playwright = await async_playwright().start()
            
            # Launch browser with anti-detection settings
            launch_options = {
                'headless': self.headless,
                'args': [
                    '--disable-blink-features=AutomationControlled',
                    '--disable-dev-shm-usage',
                    '--no-sandbox',
                    '--disable-setuid-sandbox',
                ]
            }
            
            # Only add web security args if not headless (can cause issues)
            if not self.headless:
                launch_options['args'].extend([
                    '--disable-web-security',
                    '--disable-features=IsolateOrigins,site-per-process',
                ])
            
            self.browser = await self.playwright.chromium.launch(**launch_options)
        except Exception as e:
            print(f"Error initializing browser: {e}")
            raise
        
        # Create context with realistic settings
        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent=self._get_random_user_agent(),
            locale='en-US',
            timezone_id='America/New_York',
            permissions=[],
            extra_http_headers={
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
            }
        )
        
        # Add stealth scripts to avoid detection
        await self.context.add_init_script("""
            // Override navigator.webdriver
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
            
            // Override chrome object
            window.chrome = {
                runtime: {}
            };
            
            // Override permissions
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({ state: Notification.permission }) :
                    originalQuery(parameters)
            );
            
            // Override plugins
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5]
            });
            
            // Override languages
            Object.defineProperty(navigator, 'languages', {
                get: () => ['en-US', 'en']
            });
        """)
        
        try:
            self.page = await self.context.new_page()
        except Exception as e:
            print(f"Error creating page: {e}")
            if self.context:
                await self.context.close()
            if self.browser:
                await self.browser.close()
            raise
        
    async def human_like_delay(self, min_seconds: float = 1.0, max_seconds: float = 3.0):
        """Add human-like random delays"""
        delay = random.uniform(min_seconds, max_seconds)
        await asyncio.sleep(delay)
        
    async def human_like_type(self, selector: str, text: str, delay_range: tuple = (50, 150)):
        """Type text with human-like delays between keystrokes"""
        await self.page.click(selector)
        await self.human_like_delay(0.1, 0.3)
        
        for char in text:
            await self.page.type(selector, char, delay=random.randint(*delay_range))
            await asyncio.sleep(random.uniform(0.01, 0.05))
            
    async def human_like_click(self, selector: str):
        """Perform human-like click with mouse movement simulation"""
        element = await self.page.query_selector(selector)
        if element:
            box = await element.bounding_box()
            if box:
                # Move to element with slight randomness
                x = box['x'] + box['width'] / 2 + random.uniform(-5, 5)
                y = box['y'] + box['height'] / 2 + random.uniform(-5, 5)
                
                await self.page.mouse.move(x, y, steps=random.randint(5, 15))
                await self.human_like_delay(0.1, 0.3)
                await self.page.mouse.click(x, y, delay=random.randint(50, 150))
                await self.human_like_delay(0.2, 0.5)
                
    async def navigate(self, url: str):
        """Navigate to URL with human-like behavior"""
        await self.page.goto(url, wait_until='networkidle')
        await self.human_like_delay(1.0, 2.0)
        
    async def random_scroll(self, scrolls: int = 3):
        """Perform random scrolling to simulate human behavior"""
        for _ in range(scrolls):
            scroll_amount = random.randint(200, 800)
            await self.page.evaluate(f'window.scrollBy(0, {scroll_amount})')
            await self.human_like_delay(0.5, 1.5)
            
    async def execute_task(self, task_config: Dict[str, Any]):
        """Execute a configured task"""
        task_type = task_config.get('type')
        
        if task_type == 'navigate':
            await self.navigate(task_config['url'])
            
        elif task_type == 'click':
            await self.human_like_click(task_config['selector'])
            
        elif task_type == 'type':
            await self.human_like_type(
                task_config['selector'],
                task_config['text']
            )
            
        elif task_type == 'wait':
            await self.human_like_delay(
                task_config.get('min', 1),
                task_config.get('max', 3)
            )
            
        elif task_type == 'scroll':
            await self.random_scroll(task_config.get('scrolls', 3))
            
        elif task_type == 'screenshot':
            await self.page.screenshot(path=task_config.get('path', 'screenshot.png'))
            
        elif task_type == 'extract':
            return await self.page.evaluate(task_config.get('script', ''))
            
    async def run_workflow(self, workflow: List[Dict[str, Any]]):
        """Run a sequence of tasks"""
        results = []
        for task in workflow:
            try:
                result = await self.execute_task(task)
                if result:
                    results.append(result)
                await self.human_like_delay(0.5, 1.5)
            except Exception as e:
                print(f"Error executing task {task.get('type')}: {e}")
                continue
        return results
        
    async def close(self):
        """Clean up resources"""
        try:
            if self.page:
                try:
                    await self.page.close()
                except:
                    pass
        except:
            pass
            
        try:
            if self.context:
                try:
                    await self.context.close()
                except:
                    pass
        except:
            pass
            
        try:
            if self.browser:
                try:
                    await self.browser.close()
                except:
                    pass
        except:
            pass
            
        try:
            if self.playwright:
                await self.playwright.stop()
        except:
            pass
            
    def _get_random_user_agent(self) -> str:
        """Get a random realistic user agent"""
        user_agents = [
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
        ]
        return random.choice(user_agents)


async def main():
    """Main execution function - customize with your tasks"""
    bot = StealthBot(headless=False)  # Set to True for headless mode
    
    try:
        await bot.initialize()
        
        # Example workflow - replace with your actual tasks
        workflow = [
            {'type': 'navigate', 'url': 'https://example.com'},
            {'type': 'wait', 'min': 2, 'max': 4},
            {'type': 'scroll', 'scrolls': 2},
        ]
        
        results = await bot.run_workflow(workflow)
        print(f"Workflow completed. Results: {results}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await bot.close()


if __name__ == '__main__':
    asyncio.run(main())

