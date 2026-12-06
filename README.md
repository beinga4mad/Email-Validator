# Email Validator

A command-line tool written in Python that checks whether an email address is valid. It can also, optionally, look up the domain in DNS to see if it can receive mail.

## Features

- Removes extra spaces around the input
- Checks the format: `name@domain.com`
- Length limits: 64 characters before `@`, 63 per domain part, 254 in total
- Dot rules: no leading dot, trailing dot, or double dots
- Domain rules: at least one dot, no hyphen at the start or end of a domain part
- Optional DNS check: looks for a mail server (MX record) and falls back to an address record (A/AAAA)
- Follows the RFC Protocols to standardize the process (not strictly)

## Requirements

- Python 3.8 or newer
- `pytest` to run the tests
- `dnspython` only if you want to use the DNS check

## Installation

```bash
git clone https://github.com/beinga4mad/Email-Validator.git
cd Email-Validator
pip install -r requirements.txt
```

## Usage

```bash
python email_validator.py
```

Example:

```
Email address: johndoe@domain.com
Also check the domain's mail server? (y/n): y
The email address is valid.
```

Answer `n` to the second question to check the format only (no internet needed).

You can also use the functions in your own code:

```python
from email_validator import is_valid_email

is_valid_email("user@example.com")                   # format only
is_valid_email("user@example.com", check_dns=True)   # format + DNS check
```

## Running the tests

```bash
pytest
```

The tests work offline. The DNS lookup is replaced with a fake answer during testing.

## Project-Email Validator structure

```
email-validator/
├── email_validator.py          # the program
├── test_email_validator.py     # tests (run with pytest)
├── requirements.txt    # pytest, dnspython
├── README.md           # this file
└── .gitignore          # files Git should ignore
```

## Functions in email_validator.py

| Function | What it does |
|---|---|
| `main()` | Asks for an email, runs the check, prints the result |
| `is_valid_email(email, check_dns=False)` | Strips spaces, checks the format, and runs the DNS check if `check_dns` is `True` |
| `is_valid_format(email)` | Checks the format only |
| `can_receive_mail(domain)` | Looks up MX, then A, then AAAA records. Returns `True` if one is found |

## Design choices

- Functional Simplicity Over Classes: Because this tool solves a focused, stateless validation problem, it uses small, single-purpose functions (`is_valid_format`, `has_mx_record`, `is_valid_email`, and `main`) rather than using classes and oop principles.
- Plain Boolean Return Values (`True` / `False`): Every validation function returns a straightforward `bool` instead of printing directly to the terminal. Keeping all `input()` and `print()` calls inside `main()` makes the core functions easy to test with `pytest` and easy to import into other Python projects.
- Optional DNS Checks (`check_mx=False` by Default): Syntax checks run offline in microseconds, while DNS queries depend on network latency and external servers. Making the MX check optional keeps offline unit tests fast and deterministic while giving users deeper domain verification when needed.
- Dependency Handling (`dnspython`): `dnspython` is used for reliable DNS MX record resolution and imported inside `has_mx_record()`. Even if `dnspython` is not installed in a user's environment, format-only validation still runs without crashing.
- Comprehensive Docstrings & Type Hints: Every module and function includes clear docstrings (explaining purpose, behavior, and relevant RFC references) alongside Python type annotations (`str`, `bool`, `None`) for readability and maintainability.
- Clean Repository Hygiene: Includes a `.gitignore` to keep local environments (`venv/`) and cache artifacts (`__pycache__/`, `.pytest_cache/`) out of version control.

## Video Walkthrough
- Watch the step-by-step explanation on YouTube:

## Limitations

This tool checks the format and whether the domain accepts mail. It cannot confirm that a specific mailbox exists. To do that, send a confirmation link or code.
