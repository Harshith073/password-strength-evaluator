"""
Suggestion generator for password improvements.
Provides actionable advice based on password analysis.
"""

from typing import List, Dict


class SuggestionGenerator:
    """Generates suggestions for improving password strength."""

    def generate_suggestions(
        self,
        password: str,
        variety: Dict,
        patterns: Dict,
        entropy: float,
    ) -> List[str]:
        """
        Generate suggestions based on password analysis.

        Args:
            password: The password being analyzed
            variety: Character variety analysis
            patterns: Detected patterns
            entropy: Password entropy value

        Returns:
            List of suggestions for improvement
        """
        suggestions = []

        # Length suggestions
        if variety["length"] < 8:
            suggestions.append(
                "⚠️ Increase length to at least 8 characters "
                "(12+ recommended for strong security)"
            )
        elif variety["length"] < 12:
            suggestions.append(
                "💡 Consider increasing length to 12+ characters for better security"
            )

        # Character variety suggestions
        missing_types = []
        if not variety["has_lowercase"]:
            missing_types.append("lowercase letters (a-z)")
        if not variety["has_uppercase"]:
            missing_types.append("uppercase letters (A-Z)")
        if not variety["has_digits"]:
            missing_types.append("numbers (0-9)")
        if not variety["has_special"]:
            missing_types.append("special characters (!@#$%^&*)")

        if missing_types:
            suggestions.append(
                f"🔤 Add {', '.join(missing_types)} for more complexity"
            )

        # Unique character suggestions
        unique_ratio = variety["unique_chars"] / max(variety["length"], 1)
        if unique_ratio < 0.5:
            suggestions.append(
                "🔄 Use more unique characters instead of repeating the same ones"
            )

        # Pattern-based suggestions
        if patterns.get("repeated_chars"):
            suggestions.append(
                "❌ Avoid repeating the same character multiple times"
            )

        if patterns.get("sequential_chars"):
            suggestions.append(
                "❌ Avoid sequential characters like 'abc' or '123'"
            )

        if patterns.get("keyboard_patterns"):
            suggestions.append(
                "⌨️ Avoid keyboard patterns like 'qwerty' or 'asdf'"
            )

        if patterns.get("dictionary_words"):
            words = ", ".join(patterns["dictionary_words"][:3])
            suggestions.append(
                f"📖 Avoid common words like '{words}'"
            )

        if patterns.get("date_patterns"):
            suggestions.append(
                "📅 Avoid using dates, years, or birth dates"
            )

        if patterns.get("repeated_sequences"):
            suggestions.append(
                "🔁 Avoid repeating sequences of characters"
            )

        # Substitution suggestions
        subs = patterns.get("common_substitutions", {})
        if subs.get("hidden_words"):
            suggestions.append(
                "🔍 Simple character substitutions (@ for a, 3 for e) "
                "don't add much security"
            )

        # Entropy-based suggestions
        if entropy < 30:
            suggestions.append(
                "📊 Very low entropy - password is highly predictable"
            )
        elif entropy < 50:
            suggestions.append(
                "📊 Low entropy - add more randomness to your password"
            )

        # Positive feedback for strong passwords
        if not suggestions:
            suggestions.append(
                "✅ Excellent! Your password follows security best practices"
            )

        # General best practices
        if len(suggestions) > 0 and suggestions[0] != "✅ Excellent! Your password follows security best practices":
            suggestions.append(
                "💡 Tip: Use a passphrase (e.g., 'Correct-Horse-Battery-Staple-49!') "
                "or a password manager to generate strong passwords"
            )

        return suggestions

    def get_strength_description(self, score: int) -> Dict[str, str]:
        """
        Get a description of password strength based on score.

        Args:
            score: Password strength score (0-100)

        Returns:
            Dictionary with strength level, color, and description
        """
        if score >= 80:
            return {
                "level": "Very Strong",
                "color": "#22c55e",  # Green
                "description": "Your password is excellent and highly secure",
                "icon": "🛡️",
            }
        elif score >= 60:
            return {
                "level": "Strong",
                "color": "#84cc16",  # Light green
                "description": "Your password is strong and secure",
                "icon": "✅",
            }
        elif score >= 40:
            return {
                "level": "Moderate",
                "color": "#eab308",  # Yellow
                "description": "Your password is acceptable but could be improved",
                "icon": "⚠️",
            }
        elif score >= 20:
            return {
                "level": "Weak",
                "color": "#f97316",  # Orange
                "description": "Your password is weak and should be strengthened",
                "icon": "⚡",
            }
        else:
            return {
                "level": "Very Weak",
                "color": "#ef4444",  # Red
                "description": "Your password is very weak and easily guessable",
                "icon": "❌",
            }

    def get_time_to_crack(self, entropy: float) -> str:
        """
        Estimate time to crack password based on entropy.

        Assumes 1 billion guesses per second (modern GPU).

        Args:
            entropy: Password entropy in bits

        Returns:
            Human-readable time estimate
        """
        if entropy <= 0:
            return "Instantly"

        # Number of possible combinations: 2^entropy
        # Guesses per second: 1,000,000,000 (1 billion)
        # Average time to crack: (2^entropy) / (2 * guesses_per_second)
        guesses_per_second = 1_000_000_000
        total_combinations = 2 ** entropy
        seconds_to_crack = total_combinations / (2 * guesses_per_second)

        return self._format_time(seconds_to_crack)

    def _format_time(self, seconds: float) -> str:
        """Format seconds into human-readable time."""
        if seconds < 1:
            return "Less than a second"
        elif seconds < 60:
            return f"{int(seconds)} seconds"
        elif seconds < 3600:
            minutes = int(seconds / 60)
            return f"{minutes} minute{'s' if minutes != 1 else ''}"
        elif seconds < 86400:
            hours = int(seconds / 3600)
            return f"{hours} hour{'s' if hours != 1 else ''}"
        elif seconds < 2592000:  # 30 days
            days = int(seconds / 86400)
            return f"{days} day{'s' if days != 1 else ''}"
        elif seconds < 31536000:  # 365 days
            months = int(seconds / 2592000)
            return f"{months} month{'s' if months != 1 else ''}"
        else:
            years = int(seconds / 31536000)
            if years > 1_000_000_000:
                return "Billions of years"
            elif years > 1_000_000:
                return f"{years:,} years (extremely secure)"
            else:
                return f"{years:,} years"
