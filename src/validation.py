"""Input validation rules for disk parameters, requests, and direction."""

from typing import Sequence


def validate_common(
    cylinders: int, head: int, requests: Sequence[int]
) -> None:
    if cylinders <= 0:
        raise ValueError("Disk cylinder count must be a positive integer.")
    if not 0 <= head < cylinders:
        raise ValueError(f"Initial head must be between 0 and {cylinders - 1}.")
    for request in requests:
        if not isinstance(request, int) or isinstance(request, bool):
            raise ValueError("Every request must be an integer cylinder number.")
        if not 0 <= request < cylinders:
            raise ValueError(
                f"Request {request} is outside the disk range 0 to {cylinders - 1}."
            )


def validate_direction(direction: str) -> str:
    normalized = direction.strip().lower()
    if normalized not in ("left", "right"):
        raise ValueError("Direction must be 'left' or 'right'.")
    return normalized
