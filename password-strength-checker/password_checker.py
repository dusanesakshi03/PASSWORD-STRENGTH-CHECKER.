import string

COMMON_PASSWORDS = {
    "123456",
    "password",
    "qwerty",
    "12345678",
    "abc123",
    "admin",
    "letmein",
}


class PasswordChecker:
    def __init__(self, password):
        self.password = password
        self.score = 0
        self.feedback = []

    def analyze(self):
        # Reset score and feedback before checking
        self.score = 0
        self.feedback = []

        # Quick check for very common passwords
        if self.password.lower() in COMMON_PASSWORDS:
            self.feedback.append("This is a very common password. Avoid it.")
            return "Weak", self.score, self.feedback

        # 1. Length check
        if len(self.password) >= 12:
            self.score += 2
        elif len(self.password) >= 8:
            self.score += 1
        else:
            self.feedback.append("Use at least 8 characters (12+ is better).")

        # 2. Uppercase check
        if any(char.isupper() for char in self.password):
            self.score += 1
        else:
            self.feedback.append("Add at least one uppercase letter (A-Z).")

        # 3. Lowercase check
        if any(char.islower() for char in self.password):
            self.score += 1
        else:
            self.feedback.append("Add at least one lowercase letter (a-z).")

        # 4. Digit check
        if any(char.isdigit() for char in self.password):
            self.score += 1
        else:
            self.feedback.append("Add at least one number (0-9).")

        # 5. Special character check
        if any(char in string.punctuation for char in self.password):
            self.score += 1
        else:
            self.feedback.append("Add at least one special character (!@#$...).")

        # Determine final strength
        if self.score >= 5:
            strength = "Strong"
        elif self.score >= 3:
            strength = "Medium"
        else:
            strength = "Weak"

        return strength, self.score, self.feedback


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ")

    checker = PasswordChecker(password)
    strength, score, feedback = checker.analyze()

    print(f"\nStrength: {strength} ({score}/6)")

    if feedback:
        print("\nSuggestions to improve:")
        for tip in feedback:
            print(f"- {tip}")
    else:
        print("Great! Your password meets all the basic checks.")


if __name__ == "__main__":
    main()