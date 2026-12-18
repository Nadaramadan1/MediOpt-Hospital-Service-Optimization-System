
"""
Unit tests for solution validation in Case 13.
"""

import unittest
import pulp

from mediopt.model import build_model
from mediopt.validation import validate_solution


class TestSolutionValidation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.problem, cls.x, cls.y, cls.data = build_model()

        cls.problem.solve(
            pulp.COIN_CMD(msg=False)
        )

    def test_optimal_solution_is_valid(self):
        result = validate_solution(
            self.x,
            self.y,
            self.data
        )

        self.assertTrue(result)

    def test_solution_respects_resource_capacities(self):
        for resource_name, resource_data in self.data["resources"].items():

            usage = sum(
                resource_data["usage_per_block"][service]
                * self.x[service].value()
                for service in self.data["services"]
            )

            self.assertLessEqual(
                usage,
                resource_data["capacity"]
            )

    def test_open_services_do_not_exceed_limit(self):
        total_open = sum(
            round(self.y[service].value())
            for service in self.data["services"]
        )

        self.assertLessEqual(
            total_open,
            self.data["max_open_services"]
        )

    def test_service_volumes_are_integer(self):
        for service in self.data["services"]:

            blocks = self.x[service].value()

            self.assertAlmostEqual(
                blocks,
                round(blocks)
            )

    def test_closed_services_have_zero_volume(self):
        for service in self.data["services"]:

            if round(self.y[service].value()) == 0:

                self.assertAlmostEqual(
                    self.x[service].value(),
                    0
                )


if __name__ == "__main__":
    unittest.main()
