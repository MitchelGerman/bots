"""
Earnings Dashboard - View your passive income statistics
"""

from passive_income_bot import EarningsTracker
import json
from datetime import datetime, timedelta


def print_dashboard():
    """Print earnings dashboard"""
    tracker = EarningsTracker()
    
    # Get reports
    daily_report = tracker.get_daily_report()
    weekly_total = tracker.get_total_earnings(7)
    monthly_total = tracker.get_total_earnings(30)
    
    print("""
╔══════════════════════════════════════════════════════════════╗
║           PASSIVE INCOME BOT - EARNINGS DASHBOARD           ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  📊 TODAY'S EARNINGS                                        ║
║  ────────────────────────────────────────────────────────   ║
║  Date: {date}
║  Total: ${total:,.2f}
║                                                              ║
║  Income Streams:                                            ║
""".format(
        date=daily_report['date'],
        total=daily_report['total']
    ))
    
    if daily_report['streams']:
        for stream, data in daily_report['streams'].items():
            print(f"║    • {stream:30s} ${data['amount']:8.2f} ({data['count']} tasks)")
    else:
        print("║    No earnings recorded today")
        
    print("""║                                                              ║
║  📈 PERIOD TOTALS                                           ║
║  ────────────────────────────────────────────────────────   ║
║  Last 7 Days:   ${weekly:,.2f}
║  Last 30 Days:  ${monthly:,.2f}
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""".format(
        weekly=weekly_total,
        monthly=monthly_total
    ))
    
    # Projections
    if daily_report['total'] > 0:
        daily_avg = daily_report['total']
        weekly_proj = daily_avg * 7
        monthly_proj = daily_avg * 30
        yearly_proj = daily_avg * 365
        
        print(f"""
📊 PROJECTIONS (based on today's earnings):
   Weekly:  ${weekly_proj:,.2f}
   Monthly: ${monthly_proj:,.2f}
   Yearly:  ${yearly_proj:,.2f}
""")


if __name__ == '__main__':
    print_dashboard()

