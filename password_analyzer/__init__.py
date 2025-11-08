"""
Password Strength Evaluator
A comprehensive tool for analyzing password strength based on entropy,
character variety, and pattern detection.
"""

from .analyzer import PasswordAnalyzer
from .entropy import calculate_entropy, calculate_shannon_entropy
from .patterns import PatternDetector
from .suggestions import SuggestionGenerator

__version__ = "1.0.0"
__all__ = [
    "PasswordAnalyzer",
    "calculate_entropy",
    "calculate_shannon_entropy",
    "PatternDetector",
    "SuggestionGenerator",
]
