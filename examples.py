#!/usr/bin/env python3
"""
Example usage of the Password Strength Evaluator library.
Demonstrates various features and use cases.
"""

from password_analyzer import PasswordAnalyzer


def example_basic_analysis():
    """Basic password analysis example."""
    print("\n" + "=" * 60)
    print("EXAMPLE 1: Basic Password Analysis")
    print("=" * 60)

    analyzer = PasswordAnalyzer()

    passwords = [
        "password",
        "Password123",
        "MyStr0ng!P@ss",
        "Correct-Horse-Battery-Staple-49!",
    ]

    for pwd in passwords:
        result = analyzer.analyze(pwd)
        print(f"\nPassword: {'*' * len(pwd)}")
        print(f"Score: {result['score']}/100")
        print(f"Strength: {result['strength']['level']}")
        print(f"Entropy: {result['entropy']} bits")
        print(f"Time to crack: {result['time_to_crack']}")


def example_pattern_detection():
    """Pattern detection example."""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Pattern Detection")
    print("=" * 60)

    analyzer = PasswordAnalyzer()

    test_cases = [
        ("qwerty123", "Keyboard pattern"),
        ("aaa111bbb", "Repeated characters"),
        ("abc123xyz", "Sequential characters"),
        ("password2020", "Dictionary word + year"),
        ("p@ssw0rd", "Common substitutions"),
    ]

    for pwd, description in test_cases:
        result = analyzer.analyze(pwd)
        patterns = result["patterns"]

        print(f"\n{description}: '{pwd}'")
        print(f"Patterns found: {patterns['pattern_count']}")
        if patterns["patterns_found"]:
            for pattern in patterns["patterns_found"][:3]:
                print(f"  • {pattern}")


def example_suggestions():
    """Suggestion generation example."""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Improvement Suggestions")
    print("=" * 60)

    analyzer = PasswordAnalyzer()
    weak_password = "pass123"

    result = analyzer.analyze(weak_password)

    print(f"\nPassword: '{weak_password}'")
    print(f"Score: {result['score']}/100")
    print("\nSuggestions:")
    for suggestion in result["suggestions"]:
        print(f"  {suggestion}")


def example_entropy_comparison():
    """Entropy comparison example."""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Entropy Comparison")
    print("=" * 60)

    analyzer = PasswordAnalyzer()

    passwords = {
        "Simple": "password",
        "Mixed case": "Password",
        "With digits": "Password123",
        "With special": "Password123!",
        "Long & complex": "MyVeryStr0ng!P@ssw0rd2024",
    }

    print("\n{:<20} {:>12} {:>15}".format("Type", "Entropy", "Time to Crack"))
    print("-" * 50)

    for name, pwd in passwords.items():
        result = analyzer.analyze(pwd)
        print("{:<20} {:>12.1f} {:>15}".format(
            name,
            result["entropy"],
            result["time_to_crack"][:15]
        ))


def example_character_variety():
    """Character variety example."""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Character Variety Impact")
    print("=" * 60)

    analyzer = PasswordAnalyzer()

    test_passwords = [
        ("lowercase", "abcdefgh"),
        ("lowercase+upper", "AbcdEfgh"),
        ("lower+upper+digits", "Abcd1234"),
        ("all types", "Abcd123!"),
    ]

    for name, pwd in test_passwords:
        result = analyzer.analyze(pwd)
        variety = result["variety"]

        print(f"\n{name}: '{pwd}'")
        print(f"Score: {result['score']:.1f}/100")
        print(f"Character types: {sum([variety['has_lowercase'], variety['has_uppercase'], variety['has_digits'], variety['has_special']])}/4")


def example_passphrase_vs_password():
    """Compare passphrase with complex password."""
    print("\n" + "=" * 60)
    print("EXAMPLE 6: Passphrase vs Complex Password")
    print("=" * 60)

    analyzer = PasswordAnalyzer()

    complex_pwd = "Xk9#mQ2$pL5&"
    passphrase = "Correct-Horse-Battery-Staple-49"

    print("\nComplex Password: (12 chars, random)")
    result1 = analyzer.analyze(complex_pwd)
    print(f"Score: {result1['score']:.1f}/100")
    print(f"Entropy: {result1['entropy']} bits")
    print(f"Time to crack: {result1['time_to_crack']}")

    print("\nPassphrase: (31 chars, memorable)")
    result2 = analyzer.analyze(passphrase)
    print(f"Score: {result2['score']:.1f}/100")
    print(f"Entropy: {result2['entropy']} bits")
    print(f"Time to crack: {result2['time_to_crack']}")

    print("\n💡 Insight: Both approaches can be strong!")
    print("   Complex passwords are random but hard to remember")
    print("   Passphrases are memorable and can be very strong")


def example_quick_check():
    """Quick check example."""
    print("\n" + "=" * 60)
    print("EXAMPLE 7: Quick Strength Check")
    print("=" * 60)

    analyzer = PasswordAnalyzer()

    passwords = [
        "pass",
        "password123",
        "MyPass123!",
        "MyStr0ng!P@ssw0rd",
        "Xk9#mQ2$pL5&nR8^tY3!",
    ]

    print("\n{:<25} {:>20}".format("Password", "Strength Level"))
    print("-" * 50)

    for pwd in passwords:
        strength = analyzer.quick_check(pwd)
        print("{:<25} {:>20}".format("*" * len(pwd), strength))


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("PASSWORD STRENGTH EVALUATOR - USAGE EXAMPLES")
    print("=" * 60)

    examples = [
        example_basic_analysis,
        example_pattern_detection,
        example_suggestions,
        example_entropy_comparison,
        example_character_variety,
        example_passphrase_vs_password,
        example_quick_check,
    ]

    for example in examples:
        example()

    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
