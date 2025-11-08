/**
 * Password Strength Evaluator - Frontend JavaScript
 * Handles real-time password analysis and UI updates
 */

class PasswordStrengthUI {
    constructor() {
        this.passwordInput = document.getElementById('password-input');
        this.toggleBtn = document.getElementById('toggle-visibility');
        this.passwordChars = document.getElementById('password-chars');
        this.strengthIcon = document.getElementById('strength-icon');
        this.strengthLevel = document.getElementById('strength-level');
        this.strengthScore = document.getElementById('strength-score');
        this.strengthDescription = document.getElementById('strength-description');
        this.progressFill = document.getElementById('progress-fill');
        this.entropyValue = document.getElementById('entropy-value');
        this.timeToCrack = document.getElementById('time-to-crack');
        this.lengthValue = document.getElementById('length-value');
        this.varietyBadges = document.getElementById('variety-badges');
        this.patternsSection = document.getElementById('patterns-section');
        this.patternsList = document.getElementById('patterns-list');
        this.suggestionsSection = document.getElementById('suggestions-section');
        this.suggestionsList = document.getElementById('suggestions-list');

        this.debounceTimer = null;
        this.isPasswordVisible = false;

        this.init();
    }

    init() {
        // Event listeners
        this.passwordInput.addEventListener('input', () => this.handlePasswordInput());
        this.toggleBtn.addEventListener('click', () => this.togglePasswordVisibility());

        // Initial state
        this.updatePasswordDisplay('');
    }

    handlePasswordInput() {
        const password = this.passwordInput.value;

        // Update visual display immediately
        this.updatePasswordDisplay(password);

        // Debounce API call
        clearTimeout(this.debounceTimer);
        this.debounceTimer = setTimeout(() => {
            this.analyzePassword(password);
        }, 300);
    }

    updatePasswordDisplay(password) {
        if (!password) {
            this.passwordChars.innerHTML = '<span style="color: var(--text-secondary);">Your password will appear here...</span>';
            return;
        }

        const chars = password.split('').map(char => {
            let className = 'char-special';
            if (/[a-z]/.test(char)) className = 'char-lowercase';
            else if (/[A-Z]/.test(char)) className = 'char-uppercase';
            else if (/[0-9]/.test(char)) className = 'char-digit';

            return `<span class="${className}">${this.escapeHtml(char)}</span>`;
        });

        this.passwordChars.innerHTML = chars.join('');
    }

    async analyzePassword(password) {
        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ password }),
            });

            const result = await response.json();
            this.updateUI(result);
        } catch (error) {
            console.error('Error analyzing password:', error);
        }
    }

    updateUI(result) {
        // Update strength indicator
        const { strength, score } = result;
        this.strengthIcon.textContent = strength.icon;
        this.strengthLevel.textContent = strength.level;
        this.strengthScore.textContent = `${score}/100`;
        this.strengthDescription.textContent = strength.description;

        // Update progress bar
        this.progressFill.style.width = `${score}%`;
        this.progressFill.style.background = strength.color;

        // Update metrics
        this.entropyValue.textContent = `${result.entropy} bits`;
        this.timeToCrack.textContent = result.time_to_crack;
        this.lengthValue.textContent = `${result.length} character${result.length !== 1 ? 's' : ''}`;

        // Update character variety
        this.updateVarietyBadges(result.variety);

        // Update patterns
        this.updatePatterns(result.patterns);

        // Update suggestions
        this.updateSuggestions(result.suggestions);
    }

    updateVarietyBadges(variety) {
        const badges = [
            { label: 'a-z', active: variety.has_lowercase, icon: '🔤' },
            { label: 'A-Z', active: variety.has_uppercase, icon: '🔠' },
            { label: '0-9', active: variety.has_digits, icon: '🔢' },
            { label: '!@#', active: variety.has_special, icon: '✨' },
        ];

        this.varietyBadges.innerHTML = badges.map(badge => `
            <span class="variety-badge ${badge.active ? 'active' : 'inactive'}">
                ${badge.icon} ${badge.label}
            </span>
        `).join('');
    }

    updatePatterns(patterns) {
        const allPatterns = patterns.patterns_found || [];

        if (allPatterns.length === 0) {
            this.patternsSection.style.display = 'none';
            return;
        }

        this.patternsSection.style.display = 'block';
        this.patternsList.innerHTML = allPatterns.map(pattern => `
            <span class="pattern-tag">${this.escapeHtml(pattern)}</span>
        `).join('');
    }

    updateSuggestions(suggestions) {
        if (!suggestions || suggestions.length === 0) {
            this.suggestionsSection.style.display = 'none';
            return;
        }

        this.suggestionsSection.style.display = 'block';
        this.suggestionsList.innerHTML = suggestions.map(suggestion => `
            <li>${this.escapeHtml(suggestion)}</li>
        `).join('');
    }

    togglePasswordVisibility() {
        this.isPasswordVisible = !this.isPasswordVisible;
        this.passwordInput.type = this.isPasswordVisible ? 'text' : 'password';
        this.toggleBtn.textContent = this.isPasswordVisible ? '🙈' : '👁️';
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new PasswordStrengthUI();
});
