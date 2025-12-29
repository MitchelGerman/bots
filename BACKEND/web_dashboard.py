"""
Web Dashboard for Passive Income Bot Management
Beautiful UI for easy bot control and monitoring
"""

from flask import Flask, render_template, jsonify, request
import json
import os
import sqlite3
from datetime import datetime, timedelta
from passive_income_bot import EarningsTracker
import threading
import subprocess
import signal

app = Flask(__name__)
bot_process = None
earnings_tracker = EarningsTracker()


def get_earnings_data():
    """Get earnings data from database"""
    conn = sqlite3.connect('earnings.db')
    cursor = conn.cursor()
    
    # Today's earnings
    today = datetime.now().date().isoformat()
    cursor.execute('''
        SELECT SUM(amount) FROM earnings
        WHERE DATE(timestamp) = ? AND status = 'completed'
    ''', (today,))
    today_total = cursor.fetchone()[0] or 0.0
    
    # Weekly earnings
    week_ago = (datetime.now() - timedelta(days=7)).isoformat()
    cursor.execute('''
        SELECT SUM(amount) FROM earnings
        WHERE timestamp >= ? AND status = 'completed'
    ''', (week_ago,))
    weekly_total = cursor.fetchone()[0] or 0.0
    
    # Monthly earnings
    month_ago = (datetime.now() - timedelta(days=30)).isoformat()
    cursor.execute('''
        SELECT SUM(amount) FROM earnings
        WHERE timestamp >= ? AND status = 'completed'
    ''', (month_ago,))
    monthly_total = cursor.fetchone()[0] or 0.0
    
    # By stream
    cursor.execute('''
        SELECT income_stream, SUM(amount) as total, COUNT(*) as count
        FROM earnings
        WHERE DATE(timestamp) = ? AND status = 'completed'
        GROUP BY income_stream
    ''', (today,))
    
    streams = {}
    for row in cursor.fetchall():
        streams[row[0]] = {'amount': row[1], 'count': row[2]}
    
    conn.close()
    
    return {
        'today': today_total,
        'weekly': weekly_total,
        'monthly': monthly_total,
        'streams': streams
    }


@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')


@app.route('/api/earnings')
def api_earnings():
    """Get earnings data"""
    return jsonify(get_earnings_data())


@app.route('/api/status')
def api_status():
    """Get bot status"""
    global bot_process
    
    is_running = bot_process is not None and bot_process.poll() is None
    
    return jsonify({
        'running': is_running,
        'pid': bot_process.pid if is_running else None
    })


@app.route('/api/config')
def api_config():
    """Get current configuration"""
    try:
        with open('passive_income_config_enhanced.json', 'r') as f:
            config = json.load(f)
        return jsonify(config)
    except:
        try:
            with open('passive_income_config.json', 'r') as f:
                config = json.load(f)
            return jsonify(config)
        except:
            return jsonify({'error': 'Config file not found'})


@app.route('/api/config', methods=['POST'])
def api_update_config():
    """Update configuration"""
    try:
        config = request.json
        
        # Save to enhanced config
        with open('passive_income_config_enhanced.json', 'w') as f:
            json.dump(config, f, indent=2)
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/start', methods=['POST'])
def api_start():
    """Start the bot"""
    global bot_process
    
    if bot_process and bot_process.poll() is None:
        return jsonify({'success': False, 'message': 'Bot already running'})
    
    try:
        # Start bot in background
        bot_process = subprocess.Popen(
            ['python3', 'passive_income_bot.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return jsonify({'success': True, 'pid': bot_process.pid})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/stop', methods=['POST'])
def api_stop():
    """Stop the bot"""
    global bot_process
    
    if not bot_process or bot_process.poll() is not None:
        return jsonify({'success': False, 'message': 'Bot not running'})
    
    try:
        bot_process.terminate()
        bot_process.wait(timeout=5)
        bot_process = None
        return jsonify({'success': True})
    except:
        try:
            bot_process.kill()
            bot_process = None
            return jsonify({'success': True})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)})


@app.route('/api/maximize', methods=['POST'])
def api_maximize():
    """Run maximize earnings mode"""
    global bot_process
    
    if bot_process and bot_process.poll() is None:
        return jsonify({'success': False, 'message': 'Bot already running'})
    
    try:
        bot_process = subprocess.Popen(
            ['python3', 'maximize_earnings.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return jsonify({'success': True, 'pid': bot_process.pid})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        🌐 PASSIVE INCOME BOT - WEB DASHBOARD 🌐           ║
║                                                              ║
║  Dashboard running at: http://localhost:5000                ║
║                                                              ║
║  Open your browser and navigate to the URL above             ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True, host='0.0.0.0', port=5000)

