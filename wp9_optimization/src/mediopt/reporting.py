
"""
Reporting module for MediOpt Case 13.

Exports the optimization results to CSV and JSON files.
"""

import csv
import json
from pathlib import Path


# Project output directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = PROJECT_ROOT / "outputs" / "results"


def save_results(x, y, data, stats):
    """
    Save optimization results in CSV and JSON formats.
    """

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    services = data["services"]
    resources = data["resources"]

    results = []

    total_patients = 0
    total_opening_charges = 0
    total_service_value = 0

    # --------------------------------------------------
    # 1. Collect service results
    # --------------------------------------------------

    for service in services:

        blocks = round(x[service].value())
        is_open = round(y[service].value())

        patients = blocks * data["patient_block_size"]

        service_value = (
            services[service]["value_per_block"] * blocks
        )

        opening_charge = (
            services[service]["opening_charge"] * is_open
        )

        total_patients += patients
        total_service_value += service_value
        total_opening_charges += opening_charge

        results.append({
            "service": service,
            "status": "OPEN" if is_open == 1 else "CLOSED",
            "blocks": blocks,
            "patients": patients,
            "opening_variable": is_open,
            "service_value": service_value,
            "opening_charge": opening_charge
        })

    # --------------------------------------------------
    # 2. Calculate resource utilization
    # --------------------------------------------------

    resource_results = {}

    for resource_name, resource_data in resources.items():

        usage = sum(
            resource_data["usage_per_block"][service]
            * x[service].value()
            for service in services
        )

        capacity = resource_data["capacity"]

        resource_results[resource_name] = {
            "usage": usage,
            "capacity": capacity,
            "remaining": capacity - usage
        }

    # --------------------------------------------------
    # 3. Prepare final report
    # --------------------------------------------------

    report = {
        "case_id": data["case_id"],
        "case_name": data["case_name"],
        "solver": "CBC",
        "solver_status": stats.status_str,
        "objective_value": stats.objective,
        "objective_unit": "thousand EGP",
        "total_open_services": sum(
            item["opening_variable"] for item in results
        ),
        "total_patients": total_patients,
        "total_service_value": total_service_value,
        "total_opening_charges": total_opening_charges,
        "services": results,
        "resource_utilization": resource_results
    }

    # --------------------------------------------------
    # 4. Save JSON report
    # --------------------------------------------------

    json_file = RESULTS_DIR / "solution_results.json"

    with json_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    # --------------------------------------------------
    # 5. Save CSV report
    # --------------------------------------------------

    csv_file = RESULTS_DIR / "solution_results.csv"

    with csv_file.open(
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        fieldnames = [
            "service",
            "status",
            "blocks",
            "patients",
            "opening_variable",
            "service_value",
            "opening_charge"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n" + "=" * 55)
    print("REPORT FILES SAVED SUCCESSFULLY")
    print("=" * 55)
    print(f"JSON Report: {json_file}")
    print(f"CSV Report:  {csv_file}")
    print("=" * 55)

    return report
