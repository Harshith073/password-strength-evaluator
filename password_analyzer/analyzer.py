"""
Main password analyzer that combines all analysis components.
Provides comprehensive password strength evaluation.
"""

from typing import Dict
from .entropy import (
    calculate_entropy,
    calculate_shannon_entropy,
    get_character_variety,
)
from .patterns import PatternDetector
from .suggestions import SuggestionGenerator


class PasswordAnalyzer:
    """
    Comprehensive password strength analyzer.

    Combines entropy calculation, pattern detection, and suggestion generation
    to provide a complete password strength evaluation.
    """

    def __init__(self):
        """Initialize the password analyzer."""
        self.pattern_detector = PatternDetector()
        self.suggestion_generator = SuggestionGenerator()

    def analyze(self, password: str) -> Dict:
        """
        Perform comprehensive password analysis.

        Args:
            password: The password to analyze

        Returns:
            Dictionary containing:
                - score: Overall strength score (0-100)
                - entropy: Password entropy in bits
                - shannon_entropy: Shannon entropy
                - variety: Character variety analysis
                - patterns: Detected patterns
                - suggestions: List of improvement suggestions
                - strength: Strength level description
                - time_to_crack: Estimated time to crack

        Example:
            >>> analyzer = PasswordAnalyzer()
            >>> result = analyzer.analyze("MyP@ssw0rd!")
            >>> print(result['score'])
            65
        """
        if not password:
            return self._empty_result()

        # Calculate entropy
        entropy = calculate_entropy(password)
        shannon_entropy = calculate_shannon_entropy(password)

        # Analyze character variety
        variety = get_character_variety(password)

        # Detect patterns
        patterns = self.pattern_detector.detect_all_patterns(password)

        # Calculate base score from entropy and variety
        base_score = self._calculate_base_score(entropy, variety)

        # Apply pattern penalty
        pattern_penalty = self.pattern_detector.calculate_pattern_penalty(patterns)
        final_score = max(0, base_score - pattern_penalty)

        # Generate suggestions
        suggestions = self.suggestion_generator.generate_suggestions(
            password, variety, patterns, entropy
        )

        # Get strength description
        strength = self.suggestion_generator.get_strength_description(
            int(final_score)
        )

        # Estimate time to crack
        time_to_crack = self.suggestion_generator.get_time_to_crack(entropy)

        return {
            "score": round(final_score, 1),
            "entropy": entropy,
            "shannon_entropy": shannon_entropy,
            "variety": variety,
            "patterns": patterns,
            "suggestions": suggestions,
            "strength": strength,
            "time_to_crack": time_to_crack,
            "length": len(password),
        }

    def _calculate_base_score(self, entropy: float, variety: Dict) -> float:
        """
        Calculate base score from entropy and character variety.

        Args:
            entropy: Password entropy
            variety: Character variety analysis

        Returns:
            Base score (0-100)
        """
        # Entropy score (0-60 points)
        # 0-30 bits: 0-20 points
        # 30-60 bits: 20-40 points
        # 60-90 bits: 40-55 points
        # 90+ bits: 55-60 points
        if entropy < 30:
            entropy_score = (entropy / 30) * 20
        elif entropy < 60:
            entropy_score = 20 + ((entropy - 30) / 30) * 20
        elif entropy < 90:
            entropy_score = 40 + ((entropy - 60) / 30) * 15
        else:
            entropy_score = min(60, 55 + ((entropy - 90) / 30) * 5)

        # Length score (0-15 points)
        length = variety["length"]
        if length < 8:
            length_score = (length / 8) * 5
        elif length < 12:
            length_score = 5 + ((length - 8) / 4) * 5
        elif length < 16:
            length_score = 10 + ((length - 12) / 4) * 3
        else:
            length_score = min(15, 13 + ((length - 16) / 8) * 2)

        # Character variety score (0-20 points)
        variety_count = sum([
            variety["has_lowercase"],
            variety["has_uppercase"],
            variety["has_digits"],
            variety["has_special"],
        ])
        variety_score = (variety_count / 4) * 15

        # Unique character ratio bonus (0-5 points)
        unique_ratio = variety["unique_chars"] / max(length, 1)
        uniqueness_score = unique_ratio * 5

        total_score = (
            entropy_score +
            length_score +
            variety_score +
            uniqueness_score
        )

        return min(100, total_score)

    def _empty_result(self) -> Dict:
        """Return result for empty password."""
        return {
            "score": 0,
            "entropy": 0,
            "shannon_entropy": 0,
            "variety": {
                "has_lowercase": False,
                "has_uppercase": False,
                "has_digits": False,
                "has_special": False,
                "lowercase_count": 0,
                "uppercase_count": 0,
                "digit_count": 0,
                "special_count": 0,
                "unique_chars": 0,
                "length": 0,
            },
            "patterns": {
                "repeated_chars": [],
                "sequential_chars": [],
                "keyboard_patterns": [],
                "dictionary_words": [],
                "common_substitutions": {"substitutions": [], "hidden_words": []},
                "date_patterns": [],
                "repeated_sequences": [],
                "patterns_found": [],
                "pattern_count": 0,
            },
            "suggestions": ["⚠️ Please enter a password to analyze"],
            "strength": {
                "level": "No Password",
                "color": "#9ca3af",
                "description": "Enter a password to see its strength",
                "icon": "🔒",
            },
            "time_to_crack": "N/A",
            "length": 0,
        }

    def quick_check(self, password: str) -> str:
        """
        Perform a quick password strength check.

        Args:
            password: The password to check

        Returns:
            Strength level string
        """
        result = self.analyze(password)
        return result["strength"]["level"]
