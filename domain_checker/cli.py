"""Domain availability checker CLI."""

import argparse
import sys
from typing import List

from domain_checker.checker import DomainChecker
from domain_checker.config import DEFAULT_TLDS


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="domain-checker",
        description="Check if domains are available for registration.",
    )
    parser.add_argument(
        "domains",
        nargs="+",
        help="Domain names to check (without TLD)",
    )
    parser.add_argument(
        "--tlds",
        nargs="+",
        default=DEFAULT_TLDS,
        help=f"Top-level domains to check (default: {' '.join(DEFAULT_TLDS)})",
    )
    parser.add_argument(
        "--only-available",
        action="store_true",
        help="Show only available domains",
    )

    args = parser.parse_args()

    checker = DomainChecker()
    results = checker.check_domains(args.domains, args.tlds)

    for domain, tld, available in results:
        full_domain = f"{domain}.{tld}"
        status = "AVAILABLE" if available else "TAKEN"
        if args.only_available and not available:
            continue
        print(f"{full_domain}: {status}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
