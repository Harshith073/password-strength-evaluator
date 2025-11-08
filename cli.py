#!/usr/bin/env python3
"""
Command-line interface for Password Strength Evaluator.
Provides an interactive terminal-based password analyzer.
"""

import sys
import getpass
from password_analyzer import PasswordAnalyzer


class PasswordStrengthCLI:
    """Command-line interface for password strength evaluation."""

    def __init__(self):
        """Initialize the CLI."""
        self.analyzer = PasswordAnalyzer()

    def print_banner(self):
        """Print welcome banner."""
        print("\n" + "=" * 60)
        print("🔐  PASSWORD STRENGTH EVALUATOR")
        print("=" * 60)
        print("Educational tool for password security analysis")
        print("Your password is analyzed locally and never stored\n")

    def print_result(self, result):
        """
        Print formatted analysis results.

        Args:
            result: Analysis result dictionary
        """
        # Strength level with icon
        strength = result["strength"]
        print(f"\n{strength['icon']}  STRENGTH: {strength['level']}")
        print(f"Score: {result['score']}/100")
        print("─" * 60)

        # Description
        print(f"\n{strength['description']}")

        # Metrics
        print(f"\n📊 METRICS")
        print(f"  • Entropy: {result['entropy']} bits")
        print(f"  • Shannon Entropy: {result['shannon_entropy']} bits/char")
        print(f"  • Length: {result['length']} characters")
        print(f"  • Time to Crack: {result['time_to_crack']}")

        # Character variety
        variety = result["variety"]
        print(f"\n🎨 CHARACTER VARIETY")
        print(f"  • Lowercase (a-z): {'✓' if variety['has_lowercase'] else '✗'}")
        print(f"  • Uppercase (A-Z): {'✓' if variety['has_uppercase'] else '✗'}")
        print(f"  • Digits (0-9): {'✓' if variety['has_digits'] else '✗'}")
        print(f"  • Special (!@#$): {'✓' if variety['has_special'] else '✗'}")
        print(f"  • Unique Characters: {variety['unique_chars']}")

        # Detected patterns
        patterns = result["patterns"]
        if patterns["pattern_count"] > 0:
            print(f"\n⚠️  DETECTED PATTERNS ({patterns['pattern_count']})")
            for pattern in patterns["patterns_found"]:
                print(f"  • {pattern}")

        # Suggestions
        if result["suggestions"]:
            print(f"\n💡 SUGGESTIONS FOR IMPROVEMENT")
            for suggestion in result["suggestions"]:
                print(f"  {suggestion}")

        print("\n" + "=" * 60 + "\n")

    def analyze_password(self, password):
        """
        Analyze a password and print results.

        Args:
            password: The password to analyze
        """
        result = self.analyzer.analyze(password)
        self.print_result(result)

    def interactive_mode(self):
        """Run in interactive mode."""
        self.print_banner()

        while True:
            try:
                print("Options:")
                print("  1. Analyze a password")
                print("  2. Compare passwords")
                print("  3. Exit")

                choice = input("\nSelect an option (1-3): ").strip()

                if choice == "1":
                    self.single_analysis()
                elif choice == "2":
                    self.compare_passwords()
                elif choice == "3":
                    print("\nThank you for using Password Strength Evaluator!")
                    print("Stay secure! 🔒\n")
                    break
                else:
                    print("Invalid option. Please try again.")

            except KeyboardInterrupt:
                print("\n\nExiting...")
                break
            except Exception as e:
                print(f"\nError: {e}")

    def single_analysis(self):
        """Analyze a single password."""
        print("\n" + "-" * 60)
        password = getpass.getpass("Enter password to analyze (hidden): ")

        if not password:
            print("No password entered.")
            return

        self.analyze_password(password)

    def compare_passwords(self):
        """Compare strength of two passwords."""
        print("\n" + "-" * 60)
        print("Compare two passwords\n")

        password1 = getpass.getpass("Enter first password (hidden): ")
        password2 = getpass.getpass("Enter second password (hidden): ")

        if not password1 or not password2:
            print("Both passwords are required for comparison.")
            return

        print("\n" + "=" * 60)
        print("PASSWORD 1 ANALYSIS")
        print("=" * 60)
        result1 = self.analyzer.analyze(password1)
        self.print_result(result1)

        print("=" * 60)
        print("PASSWORD 2 ANALYSIS")
        print("=" * 60)
        result2 = self.analyzer.analyze(password2)
        self.print_result(result2)

        # Comparison summary
        print("=" * 60)
        print("COMPARISON SUMMARY")
        print("=" * 60)

        if result1["score"] > result2["score"]:
            print(f"✓ Password 1 is stronger ({result1['score']:.1f} vs {result2['score']:.1f})")
        elif result2["score"] > result1["score"]:
            print(f"✓ Password 2 is stronger ({result2['score']:.1f} vs {result1['score']:.1f})")
        else:
            print(f"= Both passwords have equal strength ({result1['score']:.1f})")

        print(f"\nEntropy comparison:")
        print(f"  Password 1: {result1['entropy']} bits")
        print(f"  Password 2: {result2['entropy']} bits")

        print("\n" + "=" * 60 + "\n")


def main():
    """Main entry point."""
    cli = PasswordStrengthCLI()

    if len(sys.argv) > 1:
        # Non-interactive mode with password as argument (not recommended for security)
        password = " ".join(sys.argv[1:])
        print("\n⚠️  Warning: Passing passwords as arguments is insecure!")
        print("Use interactive mode for better security.\n")
        cli.analyze_password(password)
    else:
        # Interactive mode
        cli.interactive_mode()


if __name__ == "__main__":
    main()
