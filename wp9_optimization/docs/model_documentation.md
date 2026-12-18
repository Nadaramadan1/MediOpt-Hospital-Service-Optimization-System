# MediOpt | Hospital Service Optimization System

<p align="center">
  <strong>Case 13 — Hospital Service Activation and Volume</strong><br/>
  A Mixed Integer Linear Programming (MILP) solution for optimizing diagnostic service activation and weekly patient allocation.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/PuLP-4.3.1-159B8A?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Solver-CBC-263238?style=for-the-badge" />
  <img src="https://img.shields.io/badge/TORA-Verified-2E7D32?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Tests-15%20Passed-success?style=for-the-badge" />
</p>

---

## Overview

**MediOpt** is an optimization system developed for a community hospital planning to activate diagnostic services in a new wing.

The system determines:
- Which diagnostic services should be opened.
- How many weekly patient blocks should be allocated to each service.
- How to maximize net contribution while satisfying limited hospital resources.

Each block represents **20 patients**.

The problem is formulated as a **Mixed Integer Linear Programming (MILP)** model and implemented independently using Python/PuLP and TORA.

---

## Key Results

<p align="center">
  <table>
    <tr>
      <td align="center"><strong>308</strong><br/>Net Contribution<br/><sub>EGP thousand</sub></td>
      <td align="center"><strong>260</strong><br/>Patients<br/><sub>per week</sub></td>
      <td align="center"><strong>3</strong><br/>Activated Services</td>
    </tr>
  </table>
</p>

### Optimal Service Allocation

| Diagnostic Service | Blocks | Weekly Patients | Decision |
|:---|---:|---:|:---|
| MRI | 5 | 100 | OPEN |
| CT | 0 | 0 | CLOSED |
| Ultrasound | 4 | 80 | OPEN |
| X-ray | 4 | 80 | OPEN |
| Laboratory | 0 | 0 | CLOSED |
| **Total** | **13** | **260** | **3 Open** |

### Contribution Breakdown

| Component | Amount (EGP thousand) |
|:---|---:|
| Total block contribution | 328 |
| One-time opening charges | 20 |
| **Optimal net contribution** | **308** |

---

## Optimization Workflow

```mermaid
flowchart TD
    A["Case 13 Input Data<br/>case13.json"] --> B["Configuration Validation"]
    B --> C["MILP Model Construction"]
    C --> D["Objective Function & Constraints"]
    D --> E["CBC Optimization Solver"]
    E --> F["Optimal Integer Solution"]
    F --> G["Solution Validation"]
    G --> H["CSV & JSON Reports"]
    F --> I["TORA Independent Implementation"]
    I --> J["Cross-Validation"]
    H --> J
    J --> K["Verified Optimal Result"]
```

## Model Formulation

### Decision Variables

For each service i:

- `xᵢ`: Number of weekly blocks, integer.
- `yᵢ`: Binary activation variable (1 = Open, 0 = Closed).

### Objective Function

Maximize the hospital's net contribution:

\[
\begin{aligned}
\max Z ={}&16x_1+21x_2+35x_3+27x_4+17x_5\\
&-7y_1-11y_2-6y_3-7y_4-11y_5
\end{aligned}
\]

Opening charges are deducted once for each activated service.

### Resource Constraints

| Resource | Capacity |
|:---|---:|
| Clinical Staff | 45 |
| Equipment Time | 56 |
| Operating Budget | 53 |
| Maintenance Time | 61 |
| Patient Flow | 55 |

The model applies the following activation conditions:

\[
2y_i \leq x_i \leq 6y_i
\]

Maximum number of activated services:

\[
\sum_{i=1}^{5} y_i \leq 3
\]

Variable domains:

\[
x_i \in \mathbb{Z}_{\geq 0},\qquad y_i\in\{0,1\}
\]

---

## Resource Utilization

| Resource | Used | Capacity | Remaining |
|:---|---:|---:|---:|
| Clinical Staff | 45 | 45 | 0 |
| Equipment Time | 47 | 56 | 9 |
| Operating Budget | 21 | 53 | 32 |
| Maintenance Time | 60 | 61 | 1 |
| Patient Flow | 52 | 55 | 3 |

All five resource constraints are satisfied.

### Resource Utilization Profile

```mermaid
xychart-beta
    x-axis ["Clinical", "Equipment", "Operating", "Maintenance", "Patient Flow"]
    y-axis "Utilization (%)" 0 --> 100
    bar [100, 83.93, 39.62, 98.36, 94.55]
```

---

## Technology Stack

| Technology | Purpose |
|:---|:---|
| Python | Main implementation language |
| PuLP 4.3.1 | MILP model construction |
| CBC | Optimization solver |
| TORA 2.00 | Independent Integer Programming solution |
| JSON | Case data configuration |
| CSV / JSON | Solution reporting |
| unittest | Automated testing |

---

## Project Structure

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
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd WP9_Optimization
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

---

## Running the Model

Execute the optimization system:

```bash
python -m mediopt.solve
```

The application performs the following operations:

1. Loads and validates Case 13 configuration.
2. Builds the MILP optimization model.
3. Solves the model using CBC.
4. Validates the resulting decision variables and constraints.
5. Exports the optimal solution into CSV and JSON files.

---

## Testing

Run the complete automated test suite:

```bash
python -m unittest discover -s tests -v
```

### Test Summary

| Test Category | Result |
|:---|:---|
| Model Construction | PASS |
| Decision Variables | PASS |
| Constraint Structure | PASS |
| Optimal Solution | PASS |
| Objective Value | PASS |
| Resource Feasibility | PASS |
| Service Activation | PASS |
| Solution Validation | PASS |
| **Total** | **15 / 15 PASSED** |

---

## Independent Verification: Python vs. TORA

The model was implemented independently in Python/PuLP and TORA.

Both systems returned the same optimal integer solution.

| Verification Metric | Python / PuLP | TORA |
|:---|---:|---:|
| Optimal Objective | 308 | 308 |
| MRI Blocks | 5 | 5 |
| CT Blocks | 0 | 0 |
| Ultrasound Blocks | 4 | 4 |
| X-ray Blocks | 4 | 4 |
| Laboratory Blocks | 0 | 0 |
| Open Services | 3 | 3 |

### Branch and Bound Result

According to the TORA report:

- LP relaxation objective: 318.41
- Optimal integer objective: 308.00
- Optimal solution found at Subproblem N80.
- Absolute integrality gap: 10.41.
- Relative integrality gap: approximately 3.27%.

---

## Output Files

| File | Description |
|:---|:---|
| `solution_results.csv` | Service-level solution summary |
| `solution_results.json` | Structured optimization results |
| `model_documentation.md` | Mathematical model and implementation details |
| `verification.md` | Constraint verification and cross-validation |

---

## Documentation

Further technical details are available in:

- [Model Documentation](docs/model_documentation.md)
- [Solution Verification](docs/verification.md)

---

## Conclusion

MediOpt successfully identifies the optimal diagnostic service configuration for the hospital.

The verified solution activates **MRI, Ultrasound, and X-ray**, serving **260 patients per week** and achieving an optimal net contribution of **308 thousand EGP**.

The matching results from Python/PuLP and TORA, supported by 15 successful automated tests and independent constraint verification, establish the consistency of the implemented optimization model.

---

<p align="center">
  <strong>MediOpt — Data-Driven Hospital Service Optimization</strong><br/>
  <sub>Case 13 | Mixed Integer Linear Programming</sub>
</p>