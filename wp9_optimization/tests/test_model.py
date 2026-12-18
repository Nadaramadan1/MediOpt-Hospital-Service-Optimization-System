
"""
Unit tests for the Case 13 optimization model.
"""

import unittest

from mediopt.model import build_model


class TestOptimizationModel(unittest.TestCase):

    def test_model_builds_successfully(self):
        problem, x, y, data = build_model()

        self.assertIsNotNone(problem)
        self.assertEqual(len(x), 5)
        self.assertEqual(len(y), 5)

    def test_number_of_decision_variables(self):
        problem, x, y, data = build_model()

        total_variables = len(x) + len(y)

        self.assertEqual(total_variables, 10)

    def test_number_of_constraints(self):
        problem, x, y, data = build_model()

        self.assertEqual(len(problem.constraints()), 16)

    def test_all_services_have_decision_variables(self):
        problem, x, y, data = build_model()

        for service in data["services"]:
            self.assertIn(service, x)
            self.assertIn(service, y)

    def test_opening_variables_are_binary(self):
        problem, x, y, data = build_model()

        for service in data["services"]:
            self.assertEqual(y[service].lowBound, 0)
            self.assertEqual(y[service].upBound, 1)


if __name__ == "__main__":
    unittest.main()
