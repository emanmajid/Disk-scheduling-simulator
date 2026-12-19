"""Disk scheduling algorithm implementations."""

from typing import Callable, Dict, List, Sequence

from models import SimulationResult, finish_simulation
from validation import validate_common, validate_direction


def _linear(
    name: str, cylinders: int, head: int, requests: Sequence[int]
) -> SimulationResult:
    validate_common(cylinders, head, requests)
    order = list(requests)
    return finish_simulation(name, head, order, [head] + order)


def fcfs(cylinders: int, head: int, requests: Sequence[int]) -> SimulationResult:
    """Serve requests in the order they arrived."""
    return _linear("FCFS", cylinders, head, requests)


def sstf(cylinders: int, head: int, requests: Sequence[int]) -> SimulationResult:
    """Repeatedly serve the pending request closest to the current head."""
    validate_common(cylinders, head, requests)
    pending = list(requests)
    order: List[int] = []
    current = head
    while pending:
        # The original position in pending makes ties deterministic (first listed wins).
        chosen_index = min(range(len(pending)), key=lambda i: abs(pending[i] - current))
        current = pending.pop(chosen_index)
        order.append(current)
    return finish_simulation("SSTF", head, order, [head] + order)


def scan(
    cylinders: int, head: int, requests: Sequence[int], direction: str
) -> SimulationResult:
    """Sweep to the chosen disk edge, reverse, and serve on the return sweep."""
    validate_common(cylinders, head, requests)
    direction = validate_direction(direction)
    at_head = [r for r in requests if r == head]
    left = sorted(r for r in requests if r < head)
    right = sorted(r for r in requests if r > head)
    if direction == "right":
        order = at_head + right + list(reversed(left))
        path = [head] + at_head + right
        if left:  # Only travel to the edge if there are requests beyond it to serve.
            if path[-1] != cylinders - 1:
                path.append(cylinders - 1)
            path.extend(reversed(left))
    else:
        order = at_head + list(reversed(left)) + right
        path = [head] + at_head + list(reversed(left))
        if right:
            if path[-1] != 0:
                path.append(0)
            path.extend(right)
    return finish_simulation("SCAN", head, order, path)


def c_scan(
    cylinders: int, head: int, requests: Sequence[int], direction: str
) -> SimulationResult:
    """Sweep one way, jump to the other edge, then continue sweeping that way."""
    validate_common(cylinders, head, requests)
    direction = validate_direction(direction)
    at_head = [r for r in requests if r == head]
    left = sorted(r for r in requests if r < head)
    right = sorted(r for r in requests if r > head)
    if direction == "right":
        order = at_head + right + left
        path = [head] + at_head + right
        if left:
            if path[-1] != cylinders - 1:
                path.append(cylinders - 1)
            path.append(0)  # Circular return is displayed, but excluded from movement.
            path.extend(left)
    else:
        order = at_head + list(reversed(left)) + list(reversed(right))
        path = [head] + at_head + list(reversed(left))
        if right:
            if path[-1] != 0:
                path.append(0)
            path.append(cylinders - 1)
            path.extend(reversed(right))
    result = finish_simulation("C-SCAN", head, order, path)
    # The single edge-to-edge circular return is not counted by the conventional model.
    if left and direction == "right":
        result.total_movement -= cylinders - 1
    elif right and direction == "left":
        result.total_movement -= cylinders - 1
    result.average_movement = result.total_movement / len(order) if order else 0.0
    return result


def look(
    cylinders: int, head: int, requests: Sequence[int], direction: str
) -> SimulationResult:
    """Like SCAN, but reverse at the last request rather than a disk edge."""
    validate_common(cylinders, head, requests)
    direction = validate_direction(direction)
    at_head = [r for r in requests if r == head]
    left = sorted(r for r in requests if r < head)
    right = sorted(r for r in requests if r > head)
    order = (
        (at_head + right + list(reversed(left)))
        if direction == "right"
        else (at_head + list(reversed(left)) + right)
    )
    return finish_simulation("LOOK", head, order, [head] + order)


def c_look(
    cylinders: int, head: int, requests: Sequence[int], direction: str
) -> SimulationResult:
    """Like C-SCAN, but wrap between the last and first pending requests."""
    validate_common(cylinders, head, requests)
    direction = validate_direction(direction)
    at_head = [r for r in requests if r == head]
    left = sorted(r for r in requests if r < head)
    right = sorted(r for r in requests if r > head)
    if direction == "right":
        order = at_head + right + left
    else:
        order = at_head + list(reversed(left)) + list(reversed(right))
    # The wrap jump is a real movement and is counted by this model.
    return finish_simulation("C-LOOK", head, order, [head] + order)


ALGORITHMS: Dict[str, Callable[..., SimulationResult]] = {
    "FCFS": fcfs,
    "SSTF": sstf,
    "SCAN": scan,
    "C-SCAN": c_scan,
    "LOOK": look,
    "C-LOOK": c_look,
}
