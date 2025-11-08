"""
Pattern detection for identifying weak password patterns.
Detects dictionary words, repeated sequences, keyboard patterns, and more.
"""

import re
from typing import List, Dict, Set


class PatternDetector:
    """Detects various patterns that weaken password strength."""

    # Common keyboard patterns
    KEYBOARD_PATTERNS = [
        "qwerty", "asdfgh", "zxcvbn", "qwertyuiop", "asdfghjkl", "zxcvbnm",
        "1234567890", "qazwsx", "!@#$%^&*()", "qweasdzxc", "1qaz2wsx",
    ]

    # Common dictionary words (top weak passwords)
    COMMON_WORDS = {
        "password", "admin", "welcome", "monkey", "dragon", "master",
        "sunshine", "princess", "qwerty", "football", "shadow", "michael",
        "jennifer", "111111", "654321", "abc123", "password1", "letmein",
        "trustno1", "batman", "superman", "hello", "freedom", "whatever",
        "iloveyou", "starwars", "computer", "internet", "secret", "summer",
    }

    # Common substitution patterns
    SUBSTITUTIONS = {
        "@": "a", "4": "a", "3": "e", "1": "i", "!": "i",
        "0": "o", "$": "s", "5": "s", "7": "t", "+": "t",
        "8": "b", "9": "g",
    }

    def __init__(self):
        """Initialize the pattern detector."""
        self.detected_patterns = []

    def detect_all_patterns(self, password: str) -> Dict[str, any]:
        """
        Detect all patterns in the password.

        Args:
            password: The password to analyze

        Returns:
            Dictionary containing detected patterns and severity
        """
        self.detected_patterns = []
        lower_password = password.lower()

        patterns = {
            "repeated_chars": self._detect_repeated_chars(password),
            "sequential_chars": self._detect_sequential_chars(password),
            "keyboard_patterns": self._detect_keyboard_patterns(lower_password),
            "dictionary_words": self._detect_dictionary_words(lower_password),
            "common_substitutions": self._detect_common_substitutions(password),
            "date_patterns": self._detect_date_patterns(password),
            "repeated_sequences": self._detect_repeated_sequences(password),
            "patterns_found": self.detected_patterns.copy(),
            "pattern_count": len(self.detected_patterns),
        }

        return patterns

    def _detect_repeated_chars(self, password: str) -> List[str]:
        """Detect repeated characters (e.g., 'aaa', '111')."""
        repeated = []
        pattern = re.compile(r"(.)\1{2,}")

        for match in pattern.finditer(password):
            char = match.group(1)
            count = len(match.group(0))
            repeated.append(f"'{char}' repeated {count} times")
            self.detected_patterns.append(f"Repeated character: {char}")

        return repeated

    def _detect_sequential_chars(self, password: str) -> List[str]:
        """Detect sequential characters (e.g., 'abc', '123', 'xyz')."""
        sequential = []

        # Check for ascending sequences
        for i in range(len(password) - 2):
            if len(password[i:i+3]) == 3:
                chars = password[i:i+3]
                if self._is_sequence(chars):
                    sequential.append(f"Sequential: {chars}")
                    self.detected_patterns.append(f"Sequential pattern: {chars}")

        return sequential

    def _is_sequence(self, chars: str) -> bool:
        """Check if characters form a sequence."""
        if len(chars) < 3:
            return False

        # Check ascending
        is_ascending = all(
            ord(chars[i + 1]) - ord(chars[i]) == 1
            for i in range(len(chars) - 1)
        )

        # Check descending
        is_descending = all(
            ord(chars[i]) - ord(chars[i + 1]) == 1
            for i in range(len(chars) - 1)
        )

        return is_ascending or is_descending

    def _detect_keyboard_patterns(self, password: str) -> List[str]:
        """Detect keyboard patterns (e.g., 'qwerty', 'asdf')."""
        found = []

        for pattern in self.KEYBOARD_PATTERNS:
            if pattern in password:
                found.append(pattern)
                self.detected_patterns.append(f"Keyboard pattern: {pattern}")

            # Check reverse
            if pattern[::-1] in password:
                found.append(f"{pattern} (reversed)")
                self.detected_patterns.append(f"Keyboard pattern: {pattern[::-1]}")

        return found

    def _detect_dictionary_words(self, password: str) -> List[str]:
        """Detect common dictionary words."""
        found = []

        for word in self.COMMON_WORDS:
            if word in password:
                found.append(word)
                self.detected_patterns.append(f"Common word: {word}")

        return found

    def _detect_common_substitutions(self, password: str) -> Dict[str, List[str]]:
        """Detect common character substitutions (e.g., @ for a, 3 for e)."""
        substitutions_found = []
        deobfuscated = password.lower()

        # Replace substitutions with original characters
        for sub, original in self.SUBSTITUTIONS.items():
            if sub in password:
                substitutions_found.append(f"{sub} → {original}")
                deobfuscated = deobfuscated.replace(sub, original)

        # Check if deobfuscated password contains common words
        hidden_words = []
        for word in self.COMMON_WORDS:
            if word in deobfuscated and word not in password.lower():
                hidden_words.append(word)
                self.detected_patterns.append(
                    f"Hidden word with substitutions: {word}"
                )

        return {
            "substitutions": substitutions_found,
            "hidden_words": hidden_words,
        }

    def _detect_date_patterns(self, password: str) -> List[str]:
        """Detect date patterns (e.g., '1990', '01/01', 'jan2020')."""
        dates = []

        # Year patterns (1900-2099)
        year_pattern = re.compile(r"(19\d{2}|20\d{2})")
        years = year_pattern.findall(password)
        if years:
            dates.extend([f"Year: {year}" for year in years])
            self.detected_patterns.append("Date pattern detected")

        # Month/day patterns
        date_pattern = re.compile(r"\d{1,2}[/-]\d{1,2}")
        if date_pattern.search(password):
            dates.append("Date format detected")
            self.detected_patterns.append("Date pattern detected")

        # Month names
        months = [
            "jan", "feb", "mar", "apr", "may", "jun",
            "jul", "aug", "sep", "oct", "nov", "dec",
        ]
        for month in months:
            if month in password.lower():
                dates.append(f"Month: {month}")
                self.detected_patterns.append(f"Month name: {month}")

        return dates

    def _detect_repeated_sequences(self, password: str) -> List[str]:
        """Detect repeated sequences (e.g., 'abcabc', '123123')."""
        repeated_sequences = []

        # Check for sequences of length 2 to len(password)//2
        for seq_len in range(2, len(password) // 2 + 1):
            for i in range(len(password) - seq_len * 2 + 1):
                sequence = password[i:i + seq_len]
                remaining = password[i + seq_len:]

                if remaining.startswith(sequence):
                    repeated_sequences.append(f"Repeated sequence: {sequence}")
                    self.detected_patterns.append(
                        f"Repeated sequence: {sequence}"
                    )
                    break

        return repeated_sequences

    def calculate_pattern_penalty(self, patterns: Dict) -> float:
        """
        Calculate a penalty score based on detected patterns.

        Args:
            patterns: Dictionary of detected patterns

        Returns:
            Penalty percentage (0-100)
        """
        penalty = 0.0

        # Penalties for different pattern types
        penalty += len(patterns.get("repeated_chars", [])) * 10
        penalty += len(patterns.get("sequential_chars", [])) * 8
        penalty += len(patterns.get("keyboard_patterns", [])) * 15
        penalty += len(patterns.get("dictionary_words", [])) * 20
        penalty += len(patterns.get("date_patterns", [])) * 5
        penalty += len(patterns.get("repeated_sequences", [])) * 12

        # Penalty for substitutions with hidden words
        hidden_words = patterns.get("common_substitutions", {}).get(
            "hidden_words", []
        )
        penalty += len(hidden_words) * 15

        # Cap penalty at 100%
        return min(penalty, 100.0)
