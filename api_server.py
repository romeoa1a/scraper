"""
AI News Dashboard - API Server
Simple Flask server to trigger the scraper from the dashboard
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import subprocess
import os
import sys
import traceback

app = Flask(__name__)
CORS(app)  # Enable CORS for local development

@app.route('/run-scraper', methods=['POST'])
def run_scraper():
    """Endpoint to trigger the scraper orchestrator"""
    try:
        # Get the path to the orchestrator script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        orchestrator_path = os.path.join(script_dir, 'tools', 'orchestrator.py')
        
        print(f"Running orchestrator at: {orchestrator_path}")
        
        # Check if file exists
        if not os.path.exists(orchestrator_path):
            return jsonify({
                'success': False,
                'message': f'Orchestrator not found at {orchestrator_path}'
            }), 500
        
        # Run the orchestrator
        result = subprocess.run(
            [sys.executable, orchestrator_path],
            capture_output=True,
            text=True,
            timeout=300,  # 5 minute timeout
            cwd=script_dir  # Run from project directory
        )
        
        print(f"Return code: {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        
        if result.returncode == 0:
            return jsonify({
                'success': True,
                'message': 'Scraper completed successfully',
                'output': result.stdout,
                'articles_count': result.stdout.count('article') if result.stdout else 0
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Scraper failed',
                'error': result.stderr,
                'output': result.stdout
            }), 500
            
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'message': 'Scraper timed out after 5 minutes'
        }), 500
    except Exception as e:
        error_trace = traceback.format_exc()
        print(f"Exception: {error_trace}")
        return jsonify({
            'success': False,
            'message': f'Error running scraper: {str(e)}',
            'traceback': error_trace
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'API server is running'})

if __name__ == '__main__':
    print('🚀 AI News Dashboard API Server')
    print('📡 Running on http://localhost:5000')
    print('✅ Ready to receive scraper requests')
    print(f'📁 Working directory: {os.getcwd()}')
    app.run(host='localhost', port=5000, debug=True, use_reloader=False)
