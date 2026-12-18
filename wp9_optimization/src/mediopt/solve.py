
"""
Solver module for MediOpt Case 13.

Builds, solves, verifies, and exports the optimization solution.
"""

import pulp

from mediopt.model import build_model
from mediopt.validation import validate_solution
from mediopt.reporting import save_results


def solve_model():

    # 1. Build the mathematical model
    problem, x, y, data = build_model()

    print("\n" + "=" * 55)
    print("MEDIOPT - HOSPITAL SERVICE OPTIMIZATION")
    print("=" * 55)

    # 2. Run the CBC solver
    print("\nSolving the optimization model...\n")

    stats = problem.solve(pulp.COIN_CMD(msg=True))

    # 3. Display solver status
    print("\n" + "=" * 55)
    print("SOLVER RESULTS")
    print("=" * 55)

    print("Solver Status:", stats.status_str)

    # 4. Check for an optimal solution
    if stats.status_str != "Optimal":
        print("\nNo optimal solution was found.")
        return

    # 5. Display objective value
    print(f"\nMaximum Net Contribution: {stats.objective:.2f}")
    print("Unit: Thousand EGP")

    # 6. Display service decisions
    print("\n" + "-" * 55)
    print("SERVICE ACTIVATION AND PATIENT VOLUME")
    print("-" * 55)

    total_open_services = 0

    for service in data["services"]:

        blocks = round(x[service].value())
        is_open = round(y[service].value())

        if is_open == 1:
            total_open_services += 1
            patients = blocks * data["patient_block_size"]
            status = "OPEN"
        else:
            patients = 0
            status = "CLOSED"

        print(f"\nService: {service}")
        print(f"Status: {status}")
        print(f"Opening Variable (y): {is_open}")
        print(f"Volume Variable (x): {blocks}")
        print(f"Number of Patients: {patients}")

    print("\n" + "-" * 55)
    print("Total Open Services:", total_open_services)
    print("=" * 55)

    # 7. Verify the solution
    is_valid = validate_solution(x, y, data)

    # 8. Save results only if verification passes
    if is_valid:
        save_results(x, y, data, stats)
    else:
        print("\nReports were not saved because verification failed.")


if __name__ == "__main__":
    solve_model()
