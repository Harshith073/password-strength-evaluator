"""
Flask web application for password strength evaluation.
Provides a user-friendly interface for real-time password analysis.
"""

from flask import Flask, render_template, request, jsonify
import sys
import os

# Add parent directory to path to import password_analyzer
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from password_analyzer import PasswordAnalyzer

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

# Initialize analyzer
analyzer = PasswordAnalyzer()


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def analyze_password():
    """
    API endpoint for password analysis.

    Expects JSON with 'password' field.
    Returns complete analysis results.
    """
    data = request.get_json()
    password = data.get('password', '')

    # Perform analysis
    result = analyzer.analyze(password)

    # Return JSON response
    return jsonify(result)


@app.route('/api/quick-check', methods=['POST'])
def quick_check():
    """
    API endpoint for quick password strength check.

    Returns only the strength level.
    """
    data = request.get_json()
    password = data.get('password', '')

    strength = analyzer.quick_check(password)

    return jsonify({'strength': strength})


@app.route('/about')
def about():
    """Render the about page."""
    return render_template('about.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
