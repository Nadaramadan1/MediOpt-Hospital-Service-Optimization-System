
"""
Mathematical optimization model for MediOpt Case 13.

This module builds the Mixed Integer Linear Programming
(MILP) model using PuLP.
"""

import pulp

from mediopt.config import load_case_data


def build_model():
    """
    Build the Case 13 Mixed Integer Linear Programming model.

    Returns:
        problem: PuLP optimization problem.
        x: Dictionary of integer service-volume variables.
        y: Dictionary of binary service-opening variables.
        data: Loaded case configuration.
    """

    # Load case data
    data = load_case_data()

    services = data["services"]
    resources = data["resources"]
    rules = data["decision_variable_rules"]

    # Create the optimization problem
    problem = pulp.LpProblem(
        name="MediOpt_Hospital_Service_Activation",
        sense=pulp.LpMaximize
    )

    # --------------------------------------------------
    # 1. Decision Variables
    # --------------------------------------------------

    x = {}
    y = {}

    for service in services:

        # Number of 20-patient blocks
        x[service] = problem.add_variable(
            name=f"x_{service}",
            lowBound=0,
            cat=pulp.LpInteger
        )

        # Binary variable indicating whether service is open
        y[service] = problem.add_variable(
            name=f"y_{service}",
            lowBound=0,
            upBound=1,
            cat=pulp.LpInteger
        )

    # --------------------------------------------------
    # 2. Objective Function
    # --------------------------------------------------

    total_value = sum(
        services[service]["value_per_block"] * x[service]
        for service in services
    )

    total_opening_charges = sum(
        services[service]["opening_charge"] * y[service]
        for service in services
    )

    problem += (
        total_value - total_opening_charges,
        "Maximize_Net_Contribution"
    )

    # --------------------------------------------------
    # 3. Resource Constraints
    # --------------------------------------------------

    for resource_name, resource_data in resources.items():

        resource_usage = sum(
            resource_data["usage_per_block"][service] * x[service]
            for service in services
        )

        problem += (
            resource_usage <= resource_data["capacity"],
            f"Resource_{resource_name}"
        )

    # --------------------------------------------------
    # 4. Service Activation Constraints
    # --------------------------------------------------

    minimum_blocks = rules["minimum_blocks_if_open"]
    maximum_blocks = rules["maximum_blocks_if_open"]

    for service in services:

        # Minimum volume if the service is open
        problem += (
            x[service] >= minimum_blocks * y[service],
            f"Minimum_Blocks_{service}"
        )

        # Maximum volume if the service is open
        problem += (
            x[service] <= maximum_blocks * y[service],
            f"Maximum_Blocks_{service}"
        )

    # --------------------------------------------------
    # 5. Maximum Number of Open Services
    # --------------------------------------------------

    problem += (
        sum(y[service] for service in services)
        <= data["max_open_services"],
        "Maximum_Open_Services"
    )

    return problem, x, y, data
