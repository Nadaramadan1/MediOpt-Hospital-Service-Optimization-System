
# MediOpt – Hospital Service Activation and Volume Optimization

## Case Information

- **Case ID:** 13
- **Case Name:** Hospital Service Activation and Volume
- **Work Package:** WP9 – Software Implementation and Verification
- **Optimization Type:** Mixed Integer Linear Programming (MILP)
- **Programming Language:** Python
- **Optimization Library:** PuLP
- **Solver:** CBC

---

## 1. Project Overview

MediOpt is an optimization application developed to determine the most profitable combination of hospital services to activate and the appropriate patient volume for each selected service.

The hospital can choose from five services:

- MRI
- CT
- Ultrasound
- X-ray
- Laboratory

The model maximizes the total net contribution while considering service opening charges and limited hospital resources.

The optimization model includes integer decision variables representing the number of 20-patient blocks and binary decision variables representing whether each service is opened.

---

## 2. Optimization Objective

The objective is to maximize net contribution:

**Net Contribution = Total Service Value − Total Opening Charges**

The model considers the following five resource constraints:

1. Clinical Staff
2. Equipment Time
3. Operating Budget
4. Maintenance Time
5. Patient Flow

Additional restrictions include:

- Each opened service must receive between 2 and 6 patient blocks.
- A closed service must have zero patient blocks.
- At most 3 services can be opened.
- Patient volume decisions must be integer values.
- Service opening decisions must be binary.

---

## 3. Project Structure

```text
WP9_Optimization/
│
├── data/
│   └── case13.json
│
├── docs/
│   ├── model_documentation.md
│   └── verification.md
│
├── outputs/
│   ├── logs/
│   └── results/
│       ├── solution_results.csv
│       └── solution_results.json
│
├── src/
│   └── mediopt/
│       ├── __init__.py
│       ├── __main__.py
│       ├── config.py
│       ├── model.py
│       ├── reporting.py
│       ├── solve.py
│       └── validation.py
│
├── tests/
│   ├── __init__.py
│   ├── test_model.py
│   ├── test_solution.py
│   └── test_validation.py
│
├── tora/
│   └── screenshots/
│
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## 4. Requirements

The project requires:

- Python 3.12 or later
- PuLP
- CBC Solver

Install the required optimization package:

```bash
python -m pip install "pulp[cbc]"
```

---

## 5. Running the Optimization Model

Open a terminal in the project directory.

Set the Python source directory:

**Windows PowerShell:**

```powershell
$env:PYTHONPATH = "src"
```

Run the optimization application:

```bash
python -m mediopt.solve
```

The application will:

1. Load and validate Case 13 data.
2. Build the MILP optimization model.
3. Solve the model using CBC.
4. Display the optimal service decisions.
5. Verify all model constraints.
6. Export the optimization results.

---

## 6. Running Automated Tests

Run all project tests using:

```bash
python -m unittest discover -s tests -v
```

The automated test suite checks:

- Model construction.
- Number of decision variables.
- Number of constraints.
- Binary variable bounds.
- Solver optimality.
- Objective value.
- Service activation decisions.
- Total patient volume.
- Resource capacity restrictions.
- Solution feasibility.

**Current test status:** 15 tests passed successfully.

---

## 7. Optimization Results

The Python implementation produced an optimal solution.

| Service | Decision | Blocks | Patients |
|---|---|---:|---:|
| MRI | Open | 5 | 100 |
| CT | Closed | 0 | 0 |
| Ultrasound | Open | 4 | 80 |
| X-ray | Open | 4 | 80 |
| Laboratory | Closed | 0 | 0 |

### Summary

- **Solver Status:** Optimal
- **Maximum Net Contribution:** 308 thousand EGP
- **Total Patients:** 260
- **Total Open Services:** 3
- **Total Service Value:** 328 thousand EGP
- **Total Opening Charges:** 20 thousand EGP

---

## 8. Output Files

The application automatically generates:

- `outputs/results/solution_results.csv` – Service-level optimization results.
- `outputs/results/solution_results.json` – Detailed optimization report, including resource utilization.

These files can be used for reviewing, analyzing, and comparing the optimization results.

---

## 9. Verification

The solution verification module checks:

- Decision variable values.
- Resource capacity constraints.
- Minimum and maximum service volumes.
- Integer restrictions.
- Binary restrictions.
- Closed-service volume restrictions.
- Maximum number of open services.

The current Python solution passed all implemented feasibility checks.

---

## 10. TORA Comparison

TORA is intended to provide an independent optimization result for comparison with the Python implementation.

The TORA solution and comparison evidence should be added after solving the same Case 13 MILP model in TORA.

---

## 11. Team Project

Developed as part of the Linear and Integer Programming Group Project.

**Case:** 13 – Hospital Service Activation and Volume  
**Work Package:** WP9 – Software Implementation and Verification
