# Password Strength Checker

A beginner-friendly Python CLI tool that checks password strength based on length, character variety, and common weak passwords.

## Features
- Flags very common weak passwords (like `123456` or `password`)
- Checks length (8+ characters, with bonus score for 12+)
- Verifies uppercase letters, lowercase letters, numbers, and special characters
- Rates passwords as **Weak**, **Medium**, or **Strong** with a score out of 6
- Gives clear suggestions to improve weak passwords

## Requirements
- Python 3.x (no external libraries needed)

## How to Run
1. Clone or download this repository.
2. Open a terminal inside the project folder.
3. Run:
   ```bash
   python password_checker.py