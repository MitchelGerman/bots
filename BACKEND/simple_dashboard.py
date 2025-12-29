"""
Simple Web Dashboard - Fixed Version
"""

from flask import Flask, render_template_string, jsonify
import json
import sqlite3
from datetime import datetime, timedelta
import os

app = Flask(__name__)

# HTML Template
DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>💰 Passive Income Bot Dashboard</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }
        .header {
            background: white;
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            text-align: center;
        }
        .header h1 {
            font-size: 2.5em;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }
        .stat-card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }
        .stat-card .label { color: #666; font-size: 0.9em; margin-bottom: 10px; }
        .stat-card .value { font-size: 2em; font-weight: bold; color: #667eea; }
        .control-panel {
            background: white;
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .btn {
            padding: 15px 30px;
            border: none;
            border-radius: 10px;
            font-size: 1em;
            font-weight: bold;
            cursor: pointer;
            margin: 5px;
            color: white;
        }
        .btn-success { background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); }
        .btn-danger { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
        .btn-warning { background: linear-gradient(135deg, #f6d365 0%, #fda085 100%); }
        .btn:hover { transform: scale(1.05); }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>💰 Passive Income Bot Dashboard</h1>
            <p>Manage your automated income generation</p>
        </div>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="label">Today's Earnings</div>
                <div class="value" id="todayEarnings">$0.00</div>
            </div>
            <div class="stat-card">
                <div class="label">This Week</div>
                <div class="value" id="weeklyEarnings">$0.00</div>
            </div>
            <div class="stat-card">
                <div class="label">This Month</div>
                <div class="value" id="monthlyEarnings">$0.00</div>
            </div>
        </div>
        
        <div class="control-panel">
            <h2>🎮 Control Panel</h2>
            <button class="btn btn-success" onclick="runBot()">▶️ Start Bot</button>
            <button class="btn btn-warning" onclick="runMaximize()">🚀 Maximize Earnings</button>
            <button class="btn btn-danger" onclick="viewEarnings()">📊 View Earnings</button>
        </div>
    </div>
    
    <script>
        async function loadEarnings() {
            try {
                const response = await fetch('/api/earnings');
                const data = await response.json();
                document.getElementById('todayEarnings').textContent = '$' + data.today.toFixed(2);
                document.getElementById('weeklyEarnings').textContent = '$' + data.weekly.toFixed(2);
                document.getElementById('monthlyEarnings').textContent = '$' + data.monthly.toFixed(2);
            } catch (e) {
                console.error('Error:', e);
            }
        }
        
        function runBot() {
            fetch('/api/run', { method: 'POST' }).then(() => alert('Bot started!'));
        }
        
        function runMaximize() {
            fetch('/api/maximize', { method: 'POST' }).then(() => alert('Maximize mode started!'));
        }
        
        function viewEarnings() {
            window.open('/api/earnings', '_blank');
        }
        
        setInterval(loadEarnings, 5000);
        loadEarnings();
    </script>
</body>
</html>
"""


def get_earnings():
    """Get earnings from database"""
    try:
        conn = sqlite3.connect('earnings.db')
        cursor = conn.cursor()
        
        today = datetime.now().date().isoformat()
        cursor.execute('SELECT SUM(amount) FROM earnings WHERE DATE(timestamp) = ? AND status = "completed"', (today,))
        today_total = cursor.fetchone()[0] or 0.0
        
        week_ago = (datetime.now() - timedelta(days=7)).isoformat()
        cursor.execute('SELECT SUM(amount) FROM earnings WHERE timestamp >= ? AND status = "completed"', (week_ago,))
        weekly_total = cursor.fetchone()[0] or 0.0
        
        month_ago = (datetime.now() - timedelta(days=30)).isoformat()
        cursor.execute('SELECT SUM(amount) FROM earnings WHERE timestamp >= ? AND status = "completed"', (month_ago,))
        monthly_total = cursor.fetchone()[0] or 0.0
        
        conn.close()
        return {'today': today_total, 'weekly': weekly_total, 'monthly': monthly_total}
    except:
        return {'today': 0.0, 'weekly': 0.0, 'monthly': 0.0}


@app.route('/')
def index():
    return render_template_string(DASHBOARD_HTML)


@app.route('/api/earnings')
def api_earnings():
    return jsonify(get_earnings())


@app.route('/api/run', methods=['POST'])
def api_run():
    import subprocess
    subprocess.Popen(['python3', 'passive_income_bot.py'])
    return jsonify({'success': True})


@app.route('/api/maximize', methods=['POST'])
def api_maximize():
    import subprocess
    subprocess.Popen(['python3', 'maximize_earnings.py'])
    return jsonify({'success': True})


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        🌐 PASSIVE INCOME BOT - WEB DASHBOARD 🌐           ║
║                                                              ║
║  Dashboard running at: http://localhost:8080                ║
║                                                              ║
║  Open your browser and navigate to the URL above             ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True, host='127.0.0.1', port=8080, use_reloader=False)

