# password-strength-checker

A Python command-line tool that evaluates password strength, warns against common passwords and repeated character runs, and provides specific advice on how to make the password stronger.

For privacy and security, the script reads input using Python's built-in `getpass` module so the password is **never displayed, printed, or saved to a file**.

## How the Score Works

The password is evaluated out of **6 points** based on the following rules:

| Check | Points |
| :--- | :---: |
| Length is 12 or more characters (8–11 earns +1) | +2 |
| Contains at least one lowercase letter (`a-z`) | +1 |
| Contains at least one uppercase letter (`A-Z`) | +1 |
| Contains at least one digit (`0-9`) | +1 |
| Contains at least one special character (e.g., `!@#$%^&*`) | +1 |
| **Penalty:** 3 or more identical characters in a row (e.g., `aaa`, `111`) | -1 |
| **Override:** Matches a list of very common passwords (e.g., `password`, `password123`, `123456`, `qwerty`) | Score reset to 0 |

### Strength Labels
- **0–2:** Weak
- **3–4:** Medium
- **5–6:** Strong

## How to Run

1. Make sure Python 3 is installed.
2. Run the script from your terminal:
   ```bash
   python password_checker.py
