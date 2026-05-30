#!/usr/bin/env python3
import os
import subprocess
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>System Admin Panel</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background-color: #f0f0f0; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 5px; }
        h1 { color: #333; }
        .form-group { margin: 15px 0; }
        input, textarea { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 3px; box-sizing: border-box; }
        button { background-color: #4CAF50; color: white; padding: 10px 20px; border: none; border-radius: 3px; cursor: pointer; }
        button:hover { background-color: #45a049; }
        .nav { margin-bottom: 20px; border-bottom: 2px solid #4CAF50; padding-bottom: 10px; }
        .nav a { margin-right: 15px; text-decoration: none; color: #4CAF50; font-weight: bold; }
        .nav a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔧 System Admin Panel</h1>
        
        <div class="nav">
            <a href="/">Home</a>
            <a href="/info">System Info</a>
            <a href="/flag">Flag</a>
            <a href="/ping">Ping Tool</a>
        </div>
        
        {{ content }}
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    content = '''
    <h2>Welcome to Docker Lab</h2>
    <p>Bu lab siz quyidagi security concepts-ni o'rganishingiz uchun mo'ljallangan:</p>
    <ul>
        <li>Command Injection</li>
        <li>System Enumeration</li>
        <li>SSH Access</li>
        <li>Privilege Escalation</li>
    </ul>
    <p><strong>Challenge:</strong> Root flagini topib, o'qing!</p>
    '''
    return render_template_string(HTML_TEMPLATE, content=content)

# ZAIF: Command Injection Vulnerability
@app.route('/ping', methods=['GET', 'POST'])
def ping():
    result = ""
    if request.method == 'POST':
        target = request.form.get('target', '')
        if target:
            # ZAIF PUNKT: shell=True va sanitize qilinmagan input!
            cmd = f"ping -c 1 {target}"
            try:
                result = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True, timeout=5)
            except subprocess.TimeoutExpired:
                result = "Error: Command timeout"
            except subprocess.CalledProcessError as e:
                result = e.output
            except Exception as e:
                result = f"Error: {str(e)}"
    
    content = f'''
    <h2>🔍 Ping Tool</h2>
    <form method="post">
        <div class="form-group">
            <label>Enter IP or Domain:</label>
            <input type="text" name="target" placeholder="127.0.0.1 yoki example.com" required>
            <button type="submit">Ping</button>
        </div>
    </form>
    '''
    
    if result:
        content += f'<h3>Result:</h3><pre style="background: #f5f5f5; padding: 10px; border-radius: 3px; overflow-x: auto;">{result}</pre>'
    
    return render_template_string(HTML_TEMPLATE, content=content)

# System enumeration endpoint
@app.route('/info')
def info():
    try:
        uname = os.popen('uname -a').read()
        whoami = os.popen('whoami').read()
        pwd = os.popen('pwd').read()
        hostname = os.popen('hostname').read()
        
        info_text = f"""System Information:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Hostname: {hostname.strip()}
OS: {uname.strip()}
Current User: {whoami.strip()}
Current Directory: {pwd.strip()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        
        content = f'<h2>ℹ️ System Information</h2><pre>{info_text}</pre>'
        return render_template_string(HTML_TEMPLATE, content=content)
    except Exception as e:
        return render_template_string(HTML_TEMPLATE, content=f'<h2>Error</h2><pre>{str(e)}</pre>')

# Flag endpoint
@app.route('/flag')
def flag():
    try:
        with open('/var/www/html/user.txt', 'r') as f:
            flag_content = f.read()
        content = f'<h2>🚩 User Flag Found!</h2><pre style="background: #ffffcc; padding: 10px; border-radius: 3px;">{flag_content}</pre>'
        return render_template_string(HTML_TEMPLATE, content=content)
    except:
        content = '<h2>Flag not found</h2>'
        return render_template_string(HTML_TEMPLATE, content=content)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)