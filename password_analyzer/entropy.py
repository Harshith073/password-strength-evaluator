"""
Entropy calculation for password strength evaluation.
Implements both pool-based and Shannon entropy calculations.
"""

import math
from collections import Counter


def calculate_entropy(password: str) -> float:
    """
    Calculate password entropy based on character pool size.

    Entropy formula: E = L * log2(R)
    where L is password length and R is the character pool size.

    Args:
        password: The password to analyze

    Returns:
        Entropy value in bits

    Example:
        >>> calculate_entropy("Password123!")
        79.19
    """
    if not password:
        return 0.0

    length = len(password)
    pool_size = _calculate_pool_size(password)

    if pool_size == 0:
        return 0.0

    # E = L * log2(R)
    entropy = length * math.log2(pool_size)
    return round(entropy, 2)


def calculate_shannon_entropy(password: str) -> float:
    """
    Calculate Shannon entropy to measure actual randomness.

    Shannon entropy measures the unpredictability of information content.
    Formula: H = -Σ(p(x) * log2(p(x)))
    where p(x) is the probability of character x.

    Args:
        password: The password to analyze

    Returns:
        Shannon entropy value in bits per character

    Example:
        >>> calculate_shannon_entropy("aaaaaa")
        0.0
        >>> calculate_shannon_entropy("abcdef")
        2.58
    """
    if not password:
        return 0.0

    # Count character frequencies
    char_counts = Counter(password)
    length = len(password)

    # Calculate probabilities and entropy
    entropy = 0.0
    for count in char_counts.values():
        probability = count / length
        if probability > 0:
            entropy -= probability * math.log2(probability)

    return round(entropy, 2)


def _calculate_pool_size(password: str) -> int:
    """
    Calculate the character pool size based on character types used.

    Args:
        password: The password to analyze

    Returns:
        Total pool size
    """
    pool_size = 0

    has_lowercase = any(c.islower() for c in password)
    has_uppercase = any(c.isupper() for c in password)
    has_digits = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)

    if has_lowercase:
        pool_size += 26  # a-z
    if has_uppercase:
        pool_size += 26  # A-Z
    if has_digits:
        pool_size += 10  # 0-9
    if has_special:
        pool_size += 32  # Common special characters

    return pool_size


def get_character_variety(password: str) -> dict:
    """
    Analyze character variety in the password.

    Args:
        password: The password to analyze

    Returns:
        Dictionary with character type flags and counts
    """
    return {
        "has_lowercase": any(c.islower() for c in password),
        "has_uppercase": any(c.isupper() for c in password),
        "has_digits": any(c.isdigit() for c in password),
        "has_special": any(not c.isalnum() for c in password),
        "lowercase_count": sum(1 for c in password if c.islower()),
        "uppercase_count": sum(1 for c in password if c.isupper()),
        "digit_count": sum(1 for c in password if c.isdigit()),
        "special_count": sum(1 for c in password if not c.isalnum()),
        "unique_chars": len(set(password)),
        "length": len(password),
    }
