
"""
Unit tests for the Case 13 optimal solution.
"""

import unittest
import pulp

from mediopt.model import build_model


class TestOptimizationSolution(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.problem, cls.x, cls.y, cls.data = build_model()

        cls.stats = cls.problem.solve(
            pulp.COIN_CMD(msg=False)
        )

    def test_solver_finds_optimal_solution(self):
        self.assertEqual(self.stats.status_str, "Optimal")

    def test_objective_value(self):
        self.assertAlmostEqual(
            self.stats.objective,
            308.0,
            places=5
        )

    def test_expected_service_decisions(self):
        expected = {
            "MRI": (5, 1),
            "CT": (0, 0),
            "Ultrasound": (4, 1),
            "X-ray": (4, 1),
            "Laboratory": (0, 0)
        }

        for service, (expected_blocks, expected_open) in expected.items():
            self.assertAlmostEqual(
                self.x[service].value(),
                expected_blocks
            )

            self.assertAlmostEqual(
                self.y[service].value(),
                expected_open
            )

    def test_total_number_of_patients(self):
        total_patients = sum(
            self.x[service].value()
            * self.data["patient_block_size"]
            for service in self.data["services"]
        )

        self.assertEqual(total_patients, 260)

    def test_number_of_open_services(self):
        total_open = sum(
            self.y[service].value()
            for service in self.data["services"]
        )

        self.assertEqual(total_open, 3)


if __name__ == "__main__":
    unittest.main()
