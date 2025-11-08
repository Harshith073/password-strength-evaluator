"""Tests for pattern detection module."""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from password_analyzer.patterns import PatternDetector


class TestPatternDetector:
    """Test pattern detection functionality."""

    def setup_method(self):
        """Set up test fixtures."""
        self.detector = PatternDetector()

    def test_detect_repeated_chars(self):
        """Test detection of repeated characters."""
        patterns = self.detector.detect_all_patterns("aaa111bbb")
        assert len(patterns["repeated_chars"]) > 0

    def test_detect_sequential_chars(self):
        """Test detection of sequential characters."""
        patterns = self.detector.detect_all_patterns("abc123xyz")
        assert len(patterns["sequential_chars"]) > 0

    def test_detect_keyboard_patterns(self):
        """Test detection of keyboard patterns."""
        patterns = self.detector.detect_all_patterns("qwerty123")
        assert len(patterns["keyboard_patterns"]) > 0
        assert "qwerty" in patterns["keyboard_patterns"]

    def test_detect_keyboard_patterns_reversed(self):
        """Test detection of reversed keyboard patterns."""
        patterns = self.detector.detect_all_patterns("ytrewq")
        assert len(patterns["keyboard_patterns"]) > 0

    def test_detect_dictionary_words(self):
        """Test detection of common dictionary words."""
        patterns = self.detector.detect_all_patterns("password123")
        assert len(patterns["dictionary_words"]) > 0
        assert "password" in patterns["dictionary_words"]

    def test_detect_date_patterns(self):
        """Test detection of date patterns."""
        patterns = self.detector.detect_all_patterns("mypass2020")
        assert len(patterns["date_patterns"]) > 0

    def test_detect_month_names(self):
        """Test detection of month names."""
        patterns = self.detector.detect_all_patterns("january2020")
        assert len(patterns["date_patterns"]) > 0

    def test_detect_common_substitutions(self):
        """Test detection of common character substitutions."""
        patterns = self.detector.detect_all_patterns("p@ssw0rd")
        subs = patterns["common_substitutions"]
        assert len(subs["substitutions"]) > 0

    def test_detect_hidden_words_with_substitutions(self):
        """Test detection of hidden words using substitutions."""
        patterns = self.detector.detect_all_patterns("p@ssw0rd")
        subs = patterns["common_substitutions"]
        assert "password" in subs["hidden_words"]

    def test_detect_repeated_sequences(self):
        """Test detection of repeated sequences."""
        patterns = self.detector.detect_all_patterns("abcabc")
        assert len(patterns["repeated_sequences"]) > 0

    def test_pattern_penalty_calculation(self):
        """Test pattern penalty calculation."""
        patterns = self.detector.detect_all_patterns("password123")
        penalty = self.detector.calculate_pattern_penalty(patterns)
        assert penalty > 0
        assert penalty <= 100

    def test_no_patterns_detected(self):
        """Test with strong password having no patterns."""
        patterns = self.detector.detect_all_patterns("Xk9#mQ2$pL5&")
        # Should have very few or no patterns
        assert patterns["pattern_count"] == 0 or patterns["pattern_count"] < 2

    def test_multiple_patterns(self):
        """Test detection of multiple patterns in one password."""
        patterns = self.detector.detect_all_patterns("password1234qwerty")
        assert patterns["pattern_count"] > 2
        assert len(patterns["dictionary_words"]) > 0
        assert len(patterns["keyboard_patterns"]) > 0
