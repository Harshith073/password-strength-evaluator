"""Tests for entropy calculation module."""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from password_analyzer.entropy import (
    calculate_entropy,
    calculate_shannon_entropy,
    get_character_variety,
)


class TestEntropyCalculation:
    """Test entropy calculation functions."""

    def test_empty_password(self):
        """Test entropy calculation with empty password."""
        assert calculate_entropy("") == 0.0
        assert calculate_shannon_entropy("") == 0.0

    def test_lowercase_only(self):
        """Test entropy with lowercase letters only."""
        entropy = calculate_entropy("password")
        assert entropy > 0
        # 8 characters, pool size 26
        expected = 8 * 4.7  # log2(26) ≈ 4.7
        assert abs(entropy - expected) < 1

    def test_mixed_case(self):
        """Test entropy with mixed case."""
        entropy = calculate_entropy("Password")
        # Pool size should be 52 (26 + 26)
        assert entropy > calculate_entropy("password")

    def test_with_digits(self):
        """Test entropy with digits."""
        entropy = calculate_entropy("Password123")
        # Pool size should be 62 (26 + 26 + 10)
        assert entropy > calculate_entropy("Password")

    def test_with_special_chars(self):
        """Test entropy with special characters."""
        entropy = calculate_entropy("Password123!")
        # Pool size should be 94 (26 + 26 + 10 + 32)
        assert entropy > calculate_entropy("Password123")

    def test_shannon_entropy_repeated_chars(self):
        """Test Shannon entropy with repeated characters."""
        # All same character should have 0 entropy
        assert calculate_shannon_entropy("aaaa") == 0.0

    def test_shannon_entropy_unique_chars(self):
        """Test Shannon entropy with unique characters."""
        # Unique characters should have higher entropy
        entropy = calculate_shannon_entropy("abcdef")
        assert entropy > 2.0  # log2(6) ≈ 2.58

    def test_character_variety(self):
        """Test character variety analysis."""
        variety = get_character_variety("Password123!")

        assert variety["has_lowercase"] is True
        assert variety["has_uppercase"] is True
        assert variety["has_digits"] is True
        assert variety["has_special"] is True
        assert variety["length"] == 12
        assert variety["lowercase_count"] == 7
        assert variety["uppercase_count"] == 1
        assert variety["digit_count"] == 3
        assert variety["special_count"] == 1

    def test_character_variety_empty(self):
        """Test character variety with empty password."""
        variety = get_character_variety("")

        assert variety["has_lowercase"] is False
        assert variety["has_uppercase"] is False
        assert variety["has_digits"] is False
        assert variety["has_special"] is False
        assert variety["length"] == 0
