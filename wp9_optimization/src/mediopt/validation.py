
"""
Solution validation module for MediOpt Case 13.

Checks solution values, resource constraints,
integer and binary restrictions, and service activation rules.
"""

import math


def validate_solution(x, y, data):

    services = data["services"]
    resources = data["resources"]
    rules = data["decision_variable_rules"]

    minimum_blocks = rules["minimum_blocks_if_open"]
    maximum_blocks = rules["maximum_blocks_if_open"]
    maximum_open_services = data["max_open_services"]

    all_valid = True
    tolerance = 1e-6

    print("\n" + "=" * 60)
    print("SOLUTION VERIFICATION REPORT")
    print("=" * 60)

    # 1. Check that all decision variables have valid values
    print("\n1. DECISION VARIABLE VALUES")
    print("-" * 60)

    for service in services:

        blocks = x[service].value()
        is_open = y[service].value()

        values_available = (
            blocks is not None
            and is_open is not None
            and math.isfinite(blocks)
            and math.isfinite(is_open)
        )

        if not values_available:
            all_valid = False

        print(
            f"{service}: "
            f"{'PASS' if values_available else 'FAIL'}"
        )

    if not all_valid:
        print("\nFINAL RESULT: INVALID OR MISSING SOLUTION VALUES")
        print("=" * 60)
        return False

    # 2. Check resource constraints
    print("\n2. RESOURCE CONSTRAINTS")
    print("-" * 60)

    for resource_name, resource_data in resources.items():

        actual_usage = sum(
            resource_data["usage_per_block"][service]
            * x[service].value()
            for service in services
        )

        capacity = resource_data["capacity"]
        remaining = capacity - actual_usage

        is_valid = actual_usage <= capacity + tolerance

        if not is_valid:
            all_valid = False

        print(
            f"{resource_name}: "
            f"Usage = {actual_usage:.2f}, "
            f"Capacity = {capacity}, "
            f"Remaining = {remaining:.2f} "
            f"--> {'PASS' if is_valid else 'FAIL'}"
        )

    # 3. Check service activation constraints
    print("\n3. SERVICE ACTIVATION CONSTRAINTS")
    print("-" * 60)

    for service in services:

        blocks = x[service].value()
        is_open = y[service].value()

        minimum_valid = (
            blocks >= minimum_blocks * is_open - tolerance
        )

        maximum_valid = (
            blocks <= maximum_blocks * is_open + tolerance
        )

        integer_valid = (
            abs(blocks - round(blocks)) <= tolerance
        )

        binary_valid = (
            abs(is_open - round(is_open)) <= tolerance
            and round(is_open) in (0, 1)
        )

        if round(is_open) == 0:
            closed_valid = abs(blocks) <= tolerance
        else:
            closed_valid = True

        if round(is_open) == 1:
            opened_valid = (
                blocks >= minimum_blocks - tolerance
                and blocks <= maximum_blocks + tolerance
            )
        else:
            opened_valid = True

        service_valid = (
            minimum_valid
            and maximum_valid
            and integer_valid
            and binary_valid
            and closed_valid
            and opened_valid
        )

        if not service_valid:
            all_valid = False

        print(
            f"{service}: "
            f"Minimum = {'PASS' if minimum_valid else 'FAIL'}, "
            f"Maximum = {'PASS' if maximum_valid else 'FAIL'}, "
            f"Integer = {'PASS' if integer_valid else 'FAIL'}, "
            f"Binary = {'PASS' if binary_valid else 'FAIL'}, "
            f"Closed Volume = {'PASS' if closed_valid else 'FAIL'}, "
            f"Opened Volume = {'PASS' if opened_valid else 'FAIL'}"
        )

    # 4. Check maximum number of open services
    print("\n4. MAXIMUM OPEN SERVICES")
    print("-" * 60)

    total_open = sum(
        round(y[service].value())
        for service in services
    )

    open_services_valid = total_open <= maximum_open_services

    if not open_services_valid:
        all_valid = False

    print(
        f"Open services = {total_open}, "
        f"Maximum allowed = {maximum_open_services} "
        f"--> {'PASS' if open_services_valid else 'FAIL'}"
    )

    # 5. Final result
    print("\n" + "=" * 60)

    if all_valid:
        print("FINAL RESULT: ALL CONSTRAINTS SATISFIED")
    else:
        print("FINAL RESULT: SOME CONSTRAINTS ARE VIOLATED")

    print("=" * 60)

    return all_valid
