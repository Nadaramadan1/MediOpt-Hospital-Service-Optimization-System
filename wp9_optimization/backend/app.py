import copy
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pulp

from mediopt.config import load_case_data

app = FastAPI(title="MediOpt Hospital Service API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class OptimizeRequest(BaseModel):
    clinical_staff: int = 45
    equipment_time: int = 56
    operating_budget: int = 53
    maintenance_time: int = 61
    patient_flow: int = 55
    max_open_services: int = 3


@app.get("/")
def home():
    return {"application": "MediOpt", "status": "running"}


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.post("/api/optimize")
def optimize(req: OptimizeRequest):
    try:
        data = copy.deepcopy(load_case_data())
        data["resources"]["clinical_staff"]["capacity"] = req.clinical_staff
        data["resources"]["equipment_time"]["capacity"] = req.equipment_time
        data["resources"]["operating_budget"]["capacity"] = req.operating_budget
        data["resources"]["maintenance_time"]["capacity"] = req.maintenance_time
        data["resources"]["patient_flow"]["capacity"] = req.patient_flow
        data["max_open_services"] = req.max_open_services

        services = data["services"]
        resources = data["resources"]
        rules = data["decision_variable_rules"]

        problem = pulp.LpProblem(name="MediOpt_Case13", sense=pulp.LpMaximize)

        x = {}
        y = {}
        for s in services:
            x[s] = problem.add_variable(
                name=f"x_{s}",
                lowBound=0,
                upBound=rules["maximum_blocks_if_open"],
                cat=pulp.LpInteger,
            )
            y[s] = problem.add_variable(
                name=f"y_{s}",
                lowBound=0,
                upBound=1,
                cat=pulp.LpInteger,
            )

        total_value = sum(services[s]["value_per_block"] * x[s] for s in services)
        total_opening = sum(services[s]["opening_charge"] * y[s] for s in services)
        problem += (total_value - total_opening, "Maximize_Net_Contribution")

        for r_name, r_data in resources.items():
            usage = sum(r_data["usage_per_block"][s] * x[s] for s in services)
            problem += (usage <= r_data["capacity"], f"Resource_{r_name}")

        min_b = rules["minimum_blocks_if_open"]
        max_b = rules["maximum_blocks_if_open"]
        for s in services:
            problem += (x[s] >= min_b * y[s], f"Min_{s}")
            problem += (x[s] <= max_b * y[s], f"Max_{s}")

        problem += (
            sum(y[s] for s in services) <= data["max_open_services"],
            "Max_Open",
        )

        stats = problem.solve(pulp.COIN_CMD(msg=False))

        if stats.status_str != "Optimal":
            return {
                "status": stats.status_str,
                "message": "No feasible optimal solution for the selected capacities.",
            }

        service_rows = []
        total_patients = 0
        total_open = 0
        for s in services:
            blocks = int(round(x[s].value()))
            is_open = int(round(y[s].value()))
            patients = blocks * data["patient_block_size"]
            total_patients += patients
            total_open += is_open
            service_rows.append(
                {
                    "service": s,
                    "status": "OPEN" if is_open == 1 else "CLOSED",
                    "blocks": blocks,
                    "patients": patients,
                    "value": blocks * services[s]["value_per_block"],
                    "opening_charge": is_open * services[s]["opening_charge"],
                }
            )

        resource_rows = []
        for r_name, r_data in resources.items():
            usage = sum(
                r_data["usage_per_block"][s] * x[s].value() for s in services
            )
            cap = r_data["capacity"]
            resource_rows.append(
                {
                    "name": r_name.replace("_", " ").title(),
                    "usage": usage,
                    "capacity": cap,
                    "utilization": round((usage / cap * 100), 1) if cap > 0 else 0,
                }
            )

        return {
            "status": "Optimal",
            "objective": round(stats.objective, 2),
            "total_patients": total_patients,
            "total_open_services": total_open,
            "max_open_services": req.max_open_services,
            "services": service_rows,
            "resources": resource_rows,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))