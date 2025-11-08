# 🔐 Password Strength Evaluator

A comprehensive, educational tool that evaluates password strength based on **entropy**, **character variety**, and **pattern detection**. This project demonstrates cryptographic principles and security best practices through mathematical analysis—no external APIs or databases required.

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)
![Tests](https://img.shields.io/badge/tests-37%20passed-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

- **🔢 Entropy Calculation**: Measures password randomness using both pool-based and Shannon entropy
- **🎨 Character Variety Analysis**: Tracks usage of lowercase, uppercase, digits, and special characters
- **🔍 Pattern Detection**: Identifies weak patterns including:
  - Common dictionary words
  - Repeated characters and sequences
  - Keyboard patterns (qwerty, asdf, etc.)
  - Sequential characters (abc, 123)
  - Date patterns and month names
  - Character substitutions (@ for a, 3 for e)
- **📊 Real-time Feedback**: Interactive web interface with instant password analysis
- **💡 Smart Suggestions**: Actionable recommendations for password improvement
- **⏱️ Time-to-Crack Estimation**: Estimates brute-force attack time based on entropy
- **🎯 Educational Focus**: Helps users understand password security principles

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/Harshith073/password-strength-evaluator.git
cd password-strength-evaluator

# Install dependencies
pip install -r requirements.txt
```

### Running the Web Application

```bash
# Start the Flask server
python web/app.py

# Open your browser to http://localhost:5000
```

### Using as a Library

```python
from password_analyzer import PasswordAnalyzer

# Create analyzer instance
analyzer = PasswordAnalyzer()

# Analyze a password
result = analyzer.analyze("MyP@ssw0rd123!")

# Print results
print(f"Score: {result['score']}/100")
print(f"Strength: {result['strength']['level']}")
print(f"Entropy: {result['entropy']} bits")
print(f"Time to crack: {result['time_to_crack']}")

# Get suggestions
for suggestion in result['suggestions']:
    print(f"  • {suggestion}")
```

## 📚 How It Works

### 1. Entropy Calculation

The tool calculates password entropy using the formula:

```
E = L × log₂(R)
```

Where:
- `L` = password length
- `R` = character pool size (26 for lowercase, 52 for mixed case, etc.)

It also computes **Shannon entropy** to measure actual randomness:

```
H = -Σ(p(x) × log₂(p(x)))
```

### 2. Pattern Detection

The analyzer detects various patterns that reduce password strength:

- **Dictionary Words**: Checks against common passwords and words
- **Keyboard Patterns**: Detects sequences like "qwerty" or "asdfgh"
- **Repeated Characters**: Identifies patterns like "aaa" or "111"
- **Sequential Characters**: Finds sequences like "abc" or "123"
- **Date Patterns**: Detects years (1990-2099) and date formats
- **Substitutions**: Identifies common substitutions like @ for a

### 3. Scoring System

The final score (0-100) is calculated from:

1. **Entropy Score** (0-60 points): Based on password randomness
2. **Length Score** (0-15 points): Rewards longer passwords
3. **Variety Score** (0-20 points): Rewards character diversity
4. **Uniqueness Score** (0-5 points): Based on unique character ratio
5. **Pattern Penalty**: Deducts points for detected patterns

## 🎨 Web Interface

The web application provides:

- **Real-time Analysis**: Instant feedback as you type
- **Visual Indicators**: Color-coded strength levels and progress bars
- **Character Visualization**: See each character type highlighted
- **Detailed Metrics**: Entropy, length, variety, and time-to-crack
- **Pattern Warnings**: Clear identification of weak patterns
- **Smart Suggestions**: Context-aware improvement recommendations
- **Best Practices**: Educational tips for creating strong passwords

## 🧪 Testing

The project includes comprehensive test coverage:

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage report
python -m pytest tests/ --cov=password_analyzer --cov-report=html
```

**Test Coverage**: 37 tests covering:
- Entropy calculations
- Pattern detection
- Character variety analysis
- Scoring system
- Suggestion generation
- Edge cases

## 📁 Project Structure

```
password-strength-evaluator/
├── password_analyzer/          # Core library
│   ├── __init__.py
│   ├── analyzer.py            # Main analyzer
│   ├── entropy.py             # Entropy calculations
│   ├── patterns.py            # Pattern detection
│   └── suggestions.py         # Suggestion generator
├── web/                       # Flask web application
│   ├── app.py                # Flask routes
│   ├── static/
│   │   ├── css/style.css     # Styling
│   │   └── js/app.js         # Frontend logic
│   └── templates/
│       └── index.html        # Main page
├── tests/                     # Test suite
│   ├── test_analyzer.py
│   ├── test_entropy.py
│   └── test_patterns.py
├── requirements.txt           # Dependencies
└── README.md                 # Documentation
```

## 🔒 Security & Privacy

**Your passwords are never sent to any server or stored anywhere.**

- All analysis happens **locally** (client-side in the browser for the web app)
- No data is transmitted over the network
- No logging or storage of passwords
- Open-source code you can audit

## 📖 Examples

### Weak Password
```python
result = analyzer.analyze("password123")
# Score: ~19/100 (Very Weak)
# Issues: Common word, sequential numbers
# Time to crack: Less than a second
```

### Moderate Password
```python
result = analyzer.analyze("MyPass123!")
# Score: ~45/100 (Moderate)
# Issues: Short length, predictable pattern
# Time to crack: Few hours
```

### Strong Password
```python
result = analyzer.analyze("Xk9#mQ2$pL5&nR8^")
# Score: ~85/100 (Very Strong)
# Time to crack: Millions of years
```

### Passphrase
```python
result = analyzer.analyze("Correct-Horse-Battery-Staple-49!")
# Score: ~78/100 (Strong)
# Time to crack: Thousands of years
```

## 🎓 Educational Value

This project demonstrates:

1. **Cryptographic Principles**: Understanding entropy and randomness
2. **Security Best Practices**: Password creation and evaluation
3. **Pattern Recognition**: Identifying weak password patterns
4. **Mathematical Logic**: Applying information theory to security
5. **Full-Stack Development**: Flask backend + interactive frontend
6. **Testing**: Comprehensive test coverage with pytest

## 🛠️ Technologies Used

- **Python 3.11+**: Core language
- **Flask 3.0**: Web framework
- **HTML/CSS/JavaScript**: Frontend
- **pytest**: Testing framework
- **Information Theory**: Entropy calculations
- **Regular Expressions**: Pattern matching

## 📝 Password Best Practices

Based on this tool's analysis, here are key recommendations:

✅ Use at least **12 characters** (16+ is better)
✅ Mix **uppercase**, **lowercase**, **numbers**, and **symbols**
✅ Avoid **dictionary words** and **common patterns**
✅ Don't use **personal information** (names, dates, etc.)
✅ Use **unique passwords** for each account
✅ Consider using a **passphrase** or **password manager**

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs
- Suggest new features
- Improve pattern detection
- Enhance the UI/UX
- Add more tests
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Inspired by password security research and NIST guidelines
- Built as an educational tool to promote security awareness
- Thanks to the open-source community for tools and libraries

## 📧 Contact

For questions, feedback, or suggestions, please open an issue on GitHub.

---

**⚠️ Disclaimer**: This tool is for educational purposes. While it provides good heuristics for password strength, no tool can guarantee perfect security. Always use unique passwords and enable two-factor authentication when available.
