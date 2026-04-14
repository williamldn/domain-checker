"""Domain checking logic."""

import socket
from typing import List, Tuple


def is_domain_available(domain: str, tld: str) -> bool:
    """Check if a domain is likely available via DNS resolution.

    Returns True if the domain does NOT resolve (potentially available).
    Returns False if the domain DOES resolve (likely taken).
    """
    full_domain = f"{domain}.{tld}"
    try:
        socket.gethostbyname(full_domain)
        return False
    except socket.gaierror:
        return True


class DomainChecker:
    """Checks domain availability."""

    def check_domains(
        self, domains: List[str], tlds: List[str]
    ) -> List[Tuple[str, str, bool]]:
        """Check multiple domains across multiple TLDs.

        Returns list of (domain, tld, available) tuples.
        """
        results = []
        for domain in domains:
            for tld in tlds:
                available = is_domain_available(domain, tld)
                results.append((domain, tld, available))
        return results
