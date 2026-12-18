
"""
Configuration loader for MediOpt Case 13.

This module loads the case data from JSON and validates
its structure before building the optimization model.
"""

import json
from pathlib import Path
from typing import Any


# Project directory:
# config.py -> mediopt -> src -> wp9_optimization
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_FILE = PROJECT_ROOT / "data" / "case13.json"


class ConfigurationError(Exception):
    """Raised when the case configuration is invalid."""


def load_case_data() -> dict[str, Any]:
    """
    Load Case 13 data from the JSON file.
    """

    if not DATA_FILE.exists():
        raise ConfigurationError(
            f"Case data file was not found: {DATA_FILE}"
        )

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

    except json.JSONDecodeError as error:
        raise ConfigurationError(
            f"Invalid JSON format: {error}"
        ) from error

    validate_case_data(data)

    return data


def validate_case_data(data: dict[str, Any]) -> None:
    """
    Validate the required case information and numerical data.
    """

    required_fields = {
        "case_id",
        "services",
        "resources",
        "max_open_services",
        "decision_variable_rules",
    }

    missing_fields = required_fields - data.keys()

    if missing_fields:
        raise ConfigurationError(
            f"Missing required fields: {sorted(missing_fields)}"
        )

    services = data["services"]
    resources = data["resources"]
    rules = data["decision_variable_rules"]

    if not isinstance(services, dict) or not services:
        raise ConfigurationError("Services must be a non-empty object.")

    if not isinstance(resources, dict) or not resources:
        raise ConfigurationError("Resources must be a non-empty object.")

    if len(services) != 5:
        raise ConfigurationError("Case 13 must contain exactly 5 services.")

    if data["max_open_services"] < 1:
        raise ConfigurationError("Maximum open services must be positive.")

    if rules["minimum_blocks_if_open"] < 1:
        raise ConfigurationError("Minimum blocks must be positive.")

    if rules["maximum_blocks_if_open"] < rules["minimum_blocks_if_open"]:
        raise ConfigurationError(
            "Maximum blocks cannot be less than minimum blocks."
        )

    for service_name, service_data in services.items():

        if "value_per_block" not in service_data:
            raise ConfigurationError(
                f"Missing value_per_block for {service_name}."
            )

        if "opening_charge" not in service_data:
            raise ConfigurationError(
                f"Missing opening_charge for {service_name}."
            )

        if service_data["value_per_block"] < 0:
            raise ConfigurationError(
                f"Negative block value for {service_name}."
            )

        if service_data["opening_charge"] < 0:
            raise ConfigurationError(
                f"Negative opening charge for {service_name}."
            )

    for resource_name, resource_data in resources.items():

        if "capacity" not in resource_data:
            raise ConfigurationError(
                f"Missing capacity for {resource_name}."
            )

        usage = resource_data.get("usage_per_block", {})

        if resource_data["capacity"] < 0:
            raise ConfigurationError(
                f"Negative capacity for {resource_name}."
            )

        for service_name in services:

            if service_name not in usage:
                raise ConfigurationError(
                    f"Missing {service_name} usage in {resource_name}."
                )

            if usage[service_name] < 0:
                raise ConfigurationError(
                    f"Negative usage for {service_name} in {resource_name}."
                )

    print("Case configuration validated successfully.")
