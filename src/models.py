"""Data structures and head movement calculations for the disk simulator."""

from dataclasses import dataclass
from typing import List


@dataclass
class SimulationResult:
    """The observable result of running one scheduling algorithm."""

    algorithm: str
    service_order: List[int]
    total_movement: int
    average_movement: float
    track_sequence: List[int]


def finish_simulation(
    name: str, head: int, order: List[int], path: List[int]
) -> SimulationResult:
    movement = sum(abs(path[i] - path[i - 1]) for i in range(1, len(path)))
    # An empty queue has no requests over which to calculate an average.
    average = movement / len(order) if order else 0.0
    return SimulationResult(name, order, movement, average, path)
