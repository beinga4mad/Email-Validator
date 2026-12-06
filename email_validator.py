"""
Email validator: checks the format and optionally, can look up the domain's MX record.

The project uses a simplified version of the following protocols:
- RFC 5322: email address format (name@domain, dots in the name part)
- RFC 1035 and RFC 1123: domain name rules and the MX record type
- RFC 5321: how mail servers use MX records to find where to deliver mail
"""

import re

# name@domain.tld
# - Domain labels cannot start or end with a hyphen (RFC 1035 / 1123)
# - Top-level domain needs at least 2 letters
email_pattern = (
    r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}"
)


def main() -> None:
    email = input("Email address: ")
    answer = input("Check the domain's mail server? (y/n): ").strip().lower()
    use_mx = answer == "y"

    if is_valid_email(email, check_mx=use_mx):
        print("The email address ios valid.")
    elif use_mx:
        print("The email is invalid, or its domain can't receive mail.")
    else:
        print("The email is not valid.")


def is_valid_email(email: str, check_mx: bool = False) -> bool:
    """Check the format, and the domain's mail server too if check_mx is True."""
    if not is_valid_format(email):
        return False

    if check_mx:
        domain = email.strip().split("@")[1]
        return has_mx_record(domain)

    return True


def is_valid_format(email: str) -> bool:
    """Check whether the provided email is in a valid format: name@domain.tld"""
    email = email.strip()

    if not re.fullmatch(email_pattern, email):
        return False

    name = email.split("@")[0]

    # RFC 5321 / 5322 length limits
    if len(email) > 254 or len(name) > 64:
        return False

    # RFC 5322: the name part can't start or end with a dot
    if name.startswith(".") or name.endswith("."):
        return False

    # Two dots in a row aren't allowed in the name (RFC 5322)
    # or in the domain, where it would mean an empty label (RFC 1035)
    return ".." not in email


def has_mx_record(domain: str) -> bool:
    """Check if a domain has a mail server. Needs dnspython (pip install dnspython).

    MX (Mail Exchange) records are defined in RFC 1035. Mail servers use them to
    find where to deliver email for a domain (RFC 5321, section 5.1).
    """
    try:
        # Imported here so format-only checks still run without dnspython
        import dns.exception
        import dns.resolver

        dns.resolver.resolve(domain, "MX", lifetime=3)
        return True
    except ImportError:
        print("Note: Install dnspython (`pip install dnspython`) to check MX records.")
        return False
    except dns.exception.DNSException:
        # NXDOMAIN: the domain doesn't exist (RFC 1035, response code 3)
        # NoAnswer: the domain exists but has no MX record (RFC 2308)
        return False


if __name__ == "__main__":
    main()