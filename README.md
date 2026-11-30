# Password Strength Checker

A simple Python program that checks how strong a password is. It is my first project, built while learning Python and cybersecurity basics.

## Features
- Checks the password against 5 rules:
  - At least 8 characters
  - Contains a digit
  - Contains an uppercase letter
  - Contains a lowercase letter
  - Contains a special character (`! @ # $ % ^ & * ( ) _ + { } : " < > ?`)
- Gives a clear message telling the user what is missing (Weak, Medium or Strong)
- Runs in a loop so many passwords can be checked, and type `exit` to quit
- Hides the password while typing using `getpass`

## Technologies Used
- Python 3
- `re` module (regular expressions)
- `getpass` module

## How to Run
1. Install Python from [python.org](https://www.python.org/downloads/)
2. Download `password_checker.py`
3. Open a terminal in the file's folder and run:

```
python password_checker.py
```

Note: the password is hidden while you type. This is normal. Type it and press Enter.

## Example Output
```
welcome to the password strength checker
Enter your password (or type 'exit' to quit):
weak: password must be at least 8 characters
Medium: password must contain a special character
strong: your password is secure!
```

| Password tried | Result |
|---|---|
| `abc` | Weak: must be at least 8 characters |
| `Hello1234` | Medium: must contain a special character |
| `Hello@1234` | Strong |

## What I Learned
- Python functions, loops and conditions
- Using `any()` and regular expressions to check text
- Why strong passwords need length and a mix of character types
- Basic input handling with `getpass`

## Future Improvements
- Check against a list of common passwords
- Detect patterns like `1234` or `qwerty`
- Build a web version with HTML, CSS and JavaScript
- Add a password generator

## Author
Made by Iqra, BSc IT student.
