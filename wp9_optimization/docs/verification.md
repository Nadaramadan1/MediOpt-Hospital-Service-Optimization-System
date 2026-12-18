# Solution Verification – Case 13

## 1. Purpose

This document verifies the optimal solution obtained from the Python/PuLP implementation and the TORA Optimization System.

Both implementations produced the same optimal objective value and decision-variable values.

## 2. Optimal Solution

The optimal decision variables are:

| Service | Blocks (x) | Open Indicator (y) | Status |
|---|---:|---:|---|
| MRI | 5 | 1 | Open |
| CT | 0 | 0 | Closed |
| Ultrasound | 4 | 1 | Open |
| X-ray | 4 | 1 | Open |
| Laboratory | 0 | 0 | Closed |

Total number of open services = 3.

Total patients = (5 + 4 + 4) × 20 = 260 patients.

Optimal net contribution = 308 thousand EGP.

## 3. Objective Function Verification

The objective function is:

Maximize:

Z = 16x1 + 21x2 + 35x3 + 27x4 + 17x5
− 7y1 − 11y2 − 6y3 − 7y4 − 11y5

Substituting the optimal solution:

Z = 16(5) + 21(0) + 35(4) + 27(4) + 17(0)
− 7(1) − 11(0) − 6(1) − 7(1) − 11(0)

Z = 80 + 140 + 108 − 20

**Z = 308 thousand EGP.**

## 4. Resource Constraints Verification

All resource constraints were checked by substituting the optimal decision variables.

### 4.1 Clinical Staff

5 + 4(0) + 7(4) + 3(4) + 2(0) = 45

45 ≤ 45 — Satisfied.

### 4.2 Equipment Time

7(5) + 4(0) + 4 + 2(4) + 2(0) = 47

47 ≤ 56 — Satisfied.

### 4.3 Operating Budget

5 + 4(0) + 3(4) + 4 + 6(0) = 21

21 ≤ 53 — Satisfied.

### 4.4 Maintenance Time

4(5) + 5(0) + 3(4) + 7(4) + 4(0) = 60

60 ≤ 61 — Satisfied.

### 4.5 Patient Flow

4(5) + 0 + 2(4) + 6(4) + 7(0) = 52

52 ≤ 55 — Satisfied.

## 5. Service Activation Constraints

For every service:

2yi ≤ xi ≤ 6yi

- MRI: 2 ≤ 5 ≤ 6 — Satisfied.
- CT: x2 = 0 and y2 = 0 — Satisfied.
- Ultrasound: 2 ≤ 4 ≤ 6 — Satisfied.
- X-ray: 2 ≤ 4 ≤ 6 — Satisfied.
- Laboratory: x5 = 0 and y5 = 0 — Satisfied.

Maximum number of open services:

y1 + y2 + y3 + y4 + y5 = 1 + 0 + 1 + 1 + 0 = 3

3 ≤ 3 — Satisfied.

All block variables are nonnegative integers, and all opening indicators are binary.

## 6. Cross-Validation: Python vs. TORA

| Measure | Python / PuLP | TORA |
|---|---:|---:|
| MRI blocks | 5 | 5 |
| CT blocks | 0 | 0 |
| Ultrasound blocks | 4 | 4 |
| X-ray blocks | 4 | 4 |
| Laboratory blocks | 0 | 0 |
| Optimal objective | 308 | 308 |
| Open services | 3 | 3 |
| Total patients | 260 | 260 |

Both software implementations produced identical optimal solutions.

## 7. Branch and Bound and Integrality Gap

According to the TORA Branch and Bound report:

- Initial LP relaxation objective value = 318.41.
- Optimal integer objective value = 308.
- Optimal solution was encountered at Subproblem N80.

The absolute integrality gap is:

318.41 − 308 = 10.41

The relative integrality gap, using the LP relaxation as the denominator, is:

(10.41 / 318.41) × 100 = 3.27%.

## 8. Conclusion

The optimal solution was independently obtained using Python/PuLP and TORA.

The objective values and all decision-variable values match exactly.

Substitution into all resource constraints, service activation constraints, and the maximum number of open services confirms that the solution is feasible.

Therefore, the verified optimal net contribution is **308 thousand EGP**, corresponding to 260 patients across three activated diagnostic services.