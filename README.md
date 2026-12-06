# student-management-system

A menu-driven academic management and performance analysis system built with Python, Pandas, and Matplotlib. The tool allows educators to manage student records, compute credit-weighted GPAs, evaluate pass/fail criteria, and visualize cohort-wide and subject-specific performance.

---

## Features

- **Full Record Management (CRUD):**
  - Add new student records with unique 3-digit ID verification.
  - Search, display, update, and delete student details and marks.
- **Credit-Weighted GPA Calculation:**
  - Automated calculation of overall totals and credit-normalized GPA on a 10-point scale.
- **Cohort & Performance Analytics:**
  - Cohort ranking sorted by GPA.
  - Class-wide reporting identifying top performers and pass/fail status.
  - Subject-by-subject averages and highest scorer identification.
  - Relative benchmarking comparing an individual student's score against class averages.
- **Data Visualizations:**
  - Mark distribution pie charts across five score bands (0–20, 20–40, 40–60, 60–80, 80–100).
  - Overall GPA distribution histogram with custom binned ranges (0 to 10).

---

## Course Weights & Academic Logic

### Weighted GPA Formula

GPA is computed across 5 subjects based on their assigned credit weights (totaling 18 credits):

| Subject | Credits |
| :--- | :--- |
| Mathematics | 4 |
| Chemistry | 4 |
| Principles of Programming (PLC) | 4 |
| Artificial Intelligence | 3 |
| Mechanical Engineering | 3 |

$$\text{GPA} = \frac{4 \times (\text{Maths} + \text{Chem} + \text{PLC}) + 3 \times (\text{AI} + \text{Mech})}{180}$$

### Passing Criteria
A student is marked as **Passed** if and only if:
1. Overall $\text{GPA} > 5.0$
2. Individual marks in each of the 5 subjects $> 20$

---

## Getting Started

### Prerequisites

Ensure you have Python 3.8+ installed along with `pandas` and `matplotlib`:

```bash
pip install pandas matplotlib
