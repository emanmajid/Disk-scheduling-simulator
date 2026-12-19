
"""Unit tests for the disk scheduling algorithms."""

import os
import sys
import unittest

# Add the src directory to Python's import path.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_PATH = os.path.join(PROJECT_ROOT, "src")
sys.path.insert(0, SRC_PATH)

from algorithms import ALGORITHMS, c_look, c_scan, fcfs, look, scan, sstf


class SchedulingTests(unittest.TestCase):

    def test_empty_requests(self):
        for algorithm in (fcfs, sstf):
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(200, 50, [])
                self.assertEqual(result.service_order, [])
                self.assertEqual(result.total_movement, 0)
                self.assertEqual(result.average_movement, 0.0)

        for algorithm in (scan, c_scan, look, c_look):
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(200, 50, [], "right")
                self.assertEqual(result.service_order, [])
                self.assertEqual(result.total_movement, 0)

    def test_single_request(self):
        result = fcfs(200, 50, [80])
        self.assertEqual(result.service_order, [80])
        self.assertEqual(result.total_movement, 30)
        self.assertEqual(result.average_movement, 30.0)
        self.assertEqual(result.track_sequence, [50, 80])

    def test_duplicate_requests_are_served_each_time(self):
        result = fcfs(100, 10, [20, 20, 5])
        self.assertEqual(result.service_order, [20, 20, 5])
        self.assertEqual(result.total_movement, 25)

    def test_request_at_initial_head_costs_zero(self):
        for algorithm in (fcfs, sstf):
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(100, 10, [10])
                self.assertEqual(result.total_movement, 0)
                self.assertEqual(result.average_movement, 0.0)

        result = look(100, 10, [10], "left")
        self.assertEqual(result.service_order, [10])
        self.assertEqual(result.total_movement, 0)

    def test_boundary_cylinders(self):
        result = scan(200, 50, [0, 199], "right")
        self.assertEqual(result.service_order, [199, 0])
        self.assertEqual(result.total_movement, 348)

        result = c_scan(200, 50, [0, 199], "right")
        self.assertEqual(result.service_order, [199, 0])
        self.assertEqual(result.total_movement, 149)

    def test_invalid_head_and_request(self):
        with self.assertRaisesRegex(ValueError, "Initial head"):
            fcfs(100, 100, [1])

        with self.assertRaisesRegex(ValueError, "outside the disk range"):
            fcfs(100, 50, [100])

        with self.assertRaisesRegex(ValueError, "positive integer"):
            fcfs(0, 0, [])

        with self.assertRaisesRegex(ValueError, "Direction"):
            scan(100, 50, [], "up")

    def test_directional_algorithms_serve_all_requests_once(self):
        requests = [10, 30, 30, 50, 90]

        for name in ("SCAN", "C-SCAN", "LOOK", "C-LOOK"):
            with self.subTest(algorithm=name):
                result = ALGORITHMS[name](100, 50, requests, "right")
                self.assertCountEqual(result.service_order, requests)


if __name__ == "__main__":
    unittest.main()
