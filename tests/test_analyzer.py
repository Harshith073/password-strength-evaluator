"""Tests for main password analyzer."""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from password_analyzer import PasswordAnalyzer


class TestPasswordAnalyzer:
    """Test main password analyzer functionality."""

    def setup_method(self):
        """Set up test fixtures."""
        self.analyzer = PasswordAnalyzer()

    def test_analyze_empty_password(self):
        """Test analysis of empty password."""
        result = self.analyzer.analyze("")
        assert result["score"] == 0
        assert result["entropy"] == 0
        assert result["strength"]["level"] == "No Password"

    def test_analyze_weak_password(self):
        """Test analysis of weak password."""
        result = self.analyzer.analyze("password")
        assert result["score"] < 40
        assert result["strength"]["level"] in ["Very Weak", "Weak"]
        assert len(result["suggestions"]) > 0

    def test_analyze_moderate_password(self):
        """Test analysis of moderate password."""
        result = self.analyzer.analyze("MyPass123")
        assert result["score"] >= 20  # Should be at least weak/moderate
        assert len(result["suggestions"]) > 0

    def test_analyze_strong_password(self):
        """Test analysis of strong password."""
        result = self.analyzer.analyze("MyStr0ng!P@ssw0rd")
        assert result["score"] >= 50
        assert result["entropy"] > 60

    def test_analyze_very_strong_password(self):
        """Test analysis of very strong password."""
        result = self.analyzer.analyze("Xk9#mQ2$pL5&nR8^tY3!")
        assert result["score"] >= 70
        assert result["strength"]["level"] in ["Strong", "Very Strong"]

    def test_suggestions_for_weak_password(self):
        """Test that suggestions are provided for weak passwords."""
        result = self.analyzer.analyze("pass")
        suggestions = result["suggestions"]
        assert len(suggestions) > 2
        assert any("length" in s.lower() for s in suggestions)

    def test_variety_detection(self):
        """Test character variety detection."""
        result = self.analyzer.analyze("Password123!")
        variety = result["variety"]
        assert variety["has_lowercase"] is True
        assert variety["has_uppercase"] is True
        assert variety["has_digits"] is True
        assert variety["has_special"] is True

    def test_pattern_detection_in_analysis(self):
        """Test that patterns are detected in analysis."""
        result = self.analyzer.analyze("password123")
        patterns = result["patterns"]
        assert patterns["pattern_count"] > 0
        assert len(patterns["dictionary_words"]) > 0

    def test_time_to_crack_estimation(self):
        """Test time to crack estimation."""
        weak = self.analyzer.analyze("pass")
        strong = self.analyzer.analyze("Xk9#mQ2$pL5&nR8^")

        # Strong password should take much longer to crack
        assert "second" not in strong["time_to_crack"].lower() or "billion" in strong["time_to_crack"].lower()

    def test_quick_check(self):
        """Test quick check functionality."""
        weak_level = self.analyzer.quick_check("password")
        strong_level = self.analyzer.quick_check("MyStr0ng!P@ssw0rd123")

        assert weak_level in ["Very Weak", "Weak"]
        assert strong_level in ["Moderate", "Strong", "Very Strong"]

    def test_length_impact_on_score(self):
        """Test that length impacts score."""
        short = self.analyzer.analyze("Aa1!")
        long = self.analyzer.analyze("Aa1!Aa1!Aa1!Aa1!")

        assert long["score"] > short["score"]

    def test_pattern_penalty_reduces_score(self):
        """Test that patterns reduce the score."""
        without_pattern = self.analyzer.analyze("Xk9#mQ2$pL5&")
        with_pattern = self.analyzer.analyze("Password123!")

        # Password with "Password" pattern should score lower
        assert with_pattern["score"] < without_pattern["score"]

    def test_entropy_values(self):
        """Test that entropy values are calculated."""
        result = self.analyzer.analyze("MyP@ssw0rd!")
        assert result["entropy"] > 0
        assert result["shannon_entropy"] > 0
        assert isinstance(result["entropy"], float)
        assert isinstance(result["shannon_entropy"], float)

    def test_result_structure(self):
        """Test that result has all expected fields."""
        result = self.analyzer.analyze("TestPassword123!")

        required_fields = [
            "score", "entropy", "shannon_entropy", "variety",
            "patterns", "suggestions", "strength", "time_to_crack", "length"
        ]

        for field in required_fields:
            assert field in result

    def test_passphrase_strength(self):
        """Test strength of passphrase-style passwords."""
        passphrase = self.analyzer.analyze("Correct-Horse-Battery-Staple-49")
        assert passphrase["score"] >= 60
        assert passphrase["entropy"] > 70
