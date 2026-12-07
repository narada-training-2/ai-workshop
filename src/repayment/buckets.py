"""Group days past due into reporting buckets."""
from __future__ import annotations


def dpd_bucket(days: int) -> str:
    """Return the bucket defined in docs/data-dictionary.md."""
    if days < 0:
        raise ValueError("days past due cannot be negative")
    if days == 0:
        return "current"
    if days <= 30:
        return "1-30"
    if days <= 60:
        return "31-60"
    if days <= 90:
        return "61-90"
    return "90+"
