"""Interactive CLI entry point and result presentation for the disk simulator."""

from typing import List, Optional

from algorithms import ALGORITHMS
from models import SimulationResult
from validation import validate_common


def _read_integer(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a whole number, such as 120.")


def _read_requests(cylinders: int) -> List[int]:
    while True:
        raw = input("Request queue (comma-separated, or blank for no requests): ").strip()
        if not raw:
            return []
        try:
            requests = [int(part.strip()) for part in raw.split(",")]
            validate_common(cylinders, 0, requests)
            return requests
        except ValueError as exc:
            print(f"Invalid request list: {exc}")


def _read_direction() -> str:
    while True:
        direction = input("Initial direction (left/right): ").strip().lower()
        if direction in ("left", "right"):
            return direction
        print("Please enter 'left' or 'right'.")


def _format_result(result: SimulationResult) -> str:
    order = " -> ".join(map(str, result.service_order)) or "(no requests)"
    path = " -> ".join(map(str, result.track_sequence))
    return (
        f"{result.algorithm}\n"
        f"  Service order: {order}\n"
        f"  Total head movement: {result.total_movement} cylinders\n"
        f"  Average movement per request: {result.average_movement:.2f} cylinders\n"
        f"  Track movement: {path}"
    )


def run_cli() -> None:
    print("Disk Scheduling Simulator")
    while True:
        cylinders = _read_integer("Number of cylinders (e.g., 200 means 0-199): ")
        if cylinders > 0:
            break
        print("Cylinder count must be greater than zero.")
    while True:
        head = _read_integer("Initial head position: ")
        if 0 <= head < cylinders:
            break
        print(f"Initial head must be between 0 and {cylinders - 1}.")
    requests = _read_requests(cylinders)
    direction: Optional[str] = None
    if any(name in ("SCAN", "C-SCAN", "LOOK", "C-LOOK") for name in ALGORITHMS):
        direction = _read_direction()

    print("\nResults")
    for name, algorithm in ALGORITHMS.items():
        if name in ("SCAN", "C-SCAN", "LOOK", "C-LOOK"):
            result = algorithm(cylinders, head, requests, direction or "right")
        else:
            result = algorithm(cylinders, head, requests)
        print(_format_result(result))


if __name__ == "__main__":
    try:
        run_cli()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
