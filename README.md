# Python Activity-Based Learning

A comprehensive, curriculum-aligned academic assignment repository featuring **10 Real-World Python Case Studies** developed for the First-Year B.Tech Computer Science and Engineering (CSE) curriculum at **Dr. RVR & NRI Institute of Technology**. Designed and implemented strictly using introductory first-year programming concepts — variables, control structures, loops, strings, lists, matrices, tuples, and formatting — without external libraries or advanced object-oriented programming.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Completed-success.svg)]()
[![Department](https://img.shields.io/badge/Department-CSE-orange.svg)]()
[![Institution](https://img.shields.io/badge/College-Dr._RVR_&_NRI_IT-red.svg)]()

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Syllabus Concepts Covered](#syllabus-concepts-covered)
3. [Case Studies Summary](#case-studies-summary)
4. [Project Structure](#project-structure)
5. [Installation and Requirements](#installation-and-requirements)
6. [How to Run the Programs](#how-to-run-the-programs)
7. [Case Studies Detailed Walkthrough and Outputs](#case-studies-detailed-walkthrough-and-outputs)
   - [Case 1: Progressive Electricity Billing](#case-study-1-progressive-electricity-billing)
   - [Case 2: Retail Billing with Multiple Discount Rules](#case-study-2-retail-billing-with-multiple-discount-rules)
   - [Case 3: Attendance Recovery Computation](#case-study-3-attendance-recovery-computation)
   - [Case 4: ATM Transaction Sequence Simulation](#case-study-4-atm-transaction-sequence-simulation)
   - [Case 5: Warehouse Inventory Reconciliation](#case-study-5-warehouse-inventory-reconciliation)
   - [Case 6: Student Performance Trend Analysis](#case-study-6-student-performance-trend-analysis)
   - [Case 7: Student Timetable Conflict Detection](#case-study-7-student-timetable-conflict-detection)
   - [Case 8: Repeated Transaction Detection](#case-study-8-repeated-transaction-detection)
   - [Case 9: Student Marks Matrix Analysis](#case-study-9-student-marks-matrix-analysis)
   - [Case 10: Tuple-Based Product Catalogue Audit](#case-study-10-tuple-based-product-catalogue-audit)
8. [Testing and Verification](#testing-and-verification)
9. [Learning Outcomes](#learning-outcomes)
10. [Author and Academic Details](#author-and-academic-details)

---

## Project Overview

Activity-Based Learning (ABL) bridges theoretical computer science fundamentals with authentic domain problem-solving. This repository contains solutions for 10 selected case studies from the official college curriculum:
- **Energy & Utilities**: Progressive multi-tier tariff calculation, peak surcharges, green rebates, and month-over-month consumption surge detection.
- **Retail Commerce**: Point-of-Sale (POS) basket itemization, category-specific sales taxes (GST), and tiered discounts with maximum concession caps.
- **Academic Analytics**: Iterative attendance threshold convergence forecasting, longitudinal performance trajectory analysis, and 2D matrix class markbook statistics.
- **Banking & Finance**: Sequence-based stateful ATM ledger simulation with balance constraints, and fraud detection scanning for repeated/duplicate transactions.
- **Operations & Logistics**: Multi-line physical stock reconciliation with shrinkage detection, institutional timetable clash detection across rooms and faculties, and immutable tuple catalogue audits.

All 10 programs are standalone, independently executable, tested across normal, alternate, and boundary conditions, and produce human-readable, professional tabular ASCII reports.

---

## Syllabus Concepts Covered

| Concept Category | Specific Topics | Case Studies |
| :--- | :--- | :--- |
| **Data Foundations** | Primitive data types (int, loat, str, ool), type casting, arithmetic, comparison and logical operators | All (1–10) |
| **Control Flow** | Two-way decisions (if-else), multi-branch conditionals (if-elif-else), nested conditions, boundary guards | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| **Definite Iteration** | or loops, 
ange() stepping, collection traversal, counter variables, nested loops | 1, 2, 4, 5, 6, 7, 8, 9, 10 |
| **Indefinite Iteration** | while loops, mathematical convergence towards eligibility thresholds | 3 |
| **Linear Collections** | Mutable lists (list), list indexing, appending, parallel synchronized lists | 1, 2, 4, 5, 6, 8 |
| **2D Collections & Matrices** | Nested lists (list of list), row iterations, column iterations, grid traversal, matrix statistics | 6, 9 |
| **Immutable Sequences** | Tuples (	uple), tuple unpacking, pairwise combinations, composite record structures | 7, 8, 10 |
| **String & Output Design** | Formatted strings (-strings), alignment flags (<, >, ^), numeric precision (:.2f), ASCII borders | All (1–10) |

---

## Case Studies Summary

| # | College ID | Case Study Title | Primary Problem | Core Logic / Formula |
| :-: | :-: | :--- | :--- | :--- |
| **01** | Case 2 | **Progressive Electricity Billing** | Multi-tier slab billing & anomaly alerts | Slabs: 0-100 @ Rs. 2.50, 101-200 @ Rs. 3.75, 201-400 @ Rs. 5.20, >400 @ Rs. 6.80; +75 fixed; 5% surcharge (>300u); 2% rebate (<=150u); surge >=25% |
| **02** | Case 7 | **Retail Billing with Discount Rules** | Itemized invoice & tiered discount caps | Grocery (5%), Electronics (18%), Clothing (12%); 5% off > Rs. 3k, 10% off > Rs. 5k, max cap Rs. 1,000; Final = (Subtotal - Discount) + Tax |
| **03** | Case 12 | **Attendance Recovery Computation** | Minimum classes to achieve 75% attendance | While loop convergence: ((attended + extra) / (conducted + extra)) * 100 >= 75.0%; semester feasibility audit |
| **04** | Case 13 | **ATM Transaction Simulation** | Stateful sequential transaction processing | Balance check; daily limit Rs. 20k; per-tx limit Rs. 10k; min balance Rs. 500; rejects overdrafts & invalid amounts |
| **05** | Case 14 | **Warehouse Stock Reconciliation** | Book inventory vs physical audit count | ariance = physical - book; discrepancy if bs(variance) >= 5; reorder alert if physical <= reorder_level |
| **06** | Case 17 | **Student Performance Trend Analysis** | Examination trajectory & subject mastery | 2D exam list traversal; delta = final - initial; classify Consistent Improver, Inconsistent, Declining; weak subjects (<50) |
| **07** | Case 23 | **Timetable Conflict Detection** | Detect classroom, faculty, & student clashes | Pairwise interval comparison: start_a < end_b and start_b < end_a; check Room collision, Faculty collision, and Section collision |
| **08** | Case 28 | **Repeated Transaction Detection** | Financial duplicate & fraud detection | (n^2)$ pairwise scan; duplicate if same account & amount within 5 minutes; flag high-value (> Rs. 50k) and velocity bursts |
| **09** | Case 42 | **Student Marks Matrix Analysis** | 2D statistical class analysis | Row student totals/averages; column subject averages; global maximum & minimum marks; grade classification (A+, A, B, C, F) |
| **10** | Case 49 | **Product Catalogue Audit** | Immutable tuple catalogue validation & audit | Tuple schema validation; total & category valuation (price * stock); stock-out risk (stock <= reorder); purchase order generation |

---

## Project Structure

`	ext
Python-Activity-Based-Learning/
│
├── README.md                                # Comprehensive project documentation
├── requirements.txt                         # Dependencies (Standard Library only for programs)
├── .gitignore                               # Git ignore configuration
│
├── programs/                                # Independent Python source code files
│   ├── case_01_progressive_electricity_billing.py
│   ├── case_02_retail_billing.py
│   ├── case_03_attendance_recovery.py
│   ├── case_04_atm_transaction_simulation.py
│   ├── case_05_warehouse_inventory.py
│   ├── case_06_student_performance.py
│   ├── case_07_timetable_conflicts.py
│   ├── case_08_repeated_transactions.py
│   ├── case_09_marks_matrix.py
│   └── case_10_product_catalogue_audit.py
│
├── docs/                                    # Academic and technical documentation
│   ├── algorithms_and_pseudocode.md         # Formal algorithms and pseudocode for all 10 programs
│   ├── flowcharts.md                        # Mermaid flowcharts for all 10 programs
│   └── test_cases.md                        # Comprehensive test matrices with edge case verification
│
├── outputs/                                 # Actual execution text outputs
│   ├── case_01_progressive_electricity_billing_output.txt
│   ├── case_02_retail_billing_output.txt
│   ├── case_03_attendance_recovery_output.txt
│   ├── case_04_atm_transaction_simulation_output.txt
│   ├── case_05_warehouse_inventory_output.txt
│   ├── case_06_student_performance_output.txt
│   ├── case_07_timetable_conflicts_output.txt
│   ├── case_08_repeated_transactions_output.txt
│   ├── case_09_marks_matrix_output.txt
│   └── case_10_product_catalogue_audit_output.txt
│
├── screenshots/                             # Terminal execution screenshots
│   ├── case_01_progressive_electricity_billing.png
│   ├── case_02_retail_billing.png
│   ├── case_03_attendance_recovery.png
│   ├── case_04_atm_transaction_simulation.png
│   ├── case_05_warehouse_inventory.png
│   ├── case_06_student_performance.png
│   ├── case_07_timetable_conflicts.png
│   ├── case_08_repeated_transactions.png
│   ├── case_09_marks_matrix.png
│   └── case_10_product_catalogue_audit.png
│
└── report/                                  # Consolidated academic report
    └── assignment_report.pdf
`

---

## Installation and Requirements

### Prerequisites
- Python 3.8 or higher installed on your system.
- Zero external dependencies required to execute any of the 10 programs (built entirely using Python\'s standard library).

### Clone the Repository
`ash
git clone https://github.com/kareembasha2008/Python-Activity-Based-Learning.git
cd Python-Activity-Based-Learning
`

---

## How to Run the Programs

Each case study program is completely independent and located in the programs/ folder. All programs feature dual execution modes: press Enter or type y to run the verified default academic demonstration dataset, or type 
 to enter custom interactive values.

`ash
# Run Case 1: Progressive Electricity Billing
python programs/case_01_progressive_electricity_billing.py

# Run Case 2: Retail Billing with Multiple Discount Rules
python programs/case_02_retail_billing.py

# Run Case 3: Attendance Recovery Computation
python programs/case_03_attendance_recovery.py

# Run Case 4: ATM Transaction Sequence Simulation
python programs/case_04_atm_transaction_simulation.py

# Run Case 5: Warehouse Inventory Reconciliation
python programs/case_05_warehouse_inventory.py

# Run Case 6: Student Performance Trend Analysis
python programs/case_06_student_performance.py

# Run Case 7: Student Timetable Conflict Detection
python programs/case_07_timetable_conflicts.py

# Run Case 8: Repeated Transaction Detection
python programs/case_08_repeated_transactions.py

# Run Case 9: Student Marks Matrix Analysis
python programs/case_09_marks_matrix.py

# Run Case 10: Tuple-Based Product Catalogue Audit
python programs/case_10_product_catalogue_audit.py
`

---

## Case Studies Detailed Walkthrough and Outputs

### Case Study 1: Progressive Electricity Billing
- **Problem**: Computes household electricity consumption across four progressive tariff slabs (0-100 units: Rs. 2.50, 101-200: Rs. 3.75, 201-400: Rs. 5.20, >400: Rs. 6.80). Adds fixed service charge (Rs. 75.00), applies 5% peak surcharge (>300 units), and 2% green rebate (<=150 units). Tracks month-over-month consumption changes and flags surge anomalies (>=25% increase).
- **Sample Run**: Evaluates 6-month cycle (Jan–Jun: 95, 140, 230, 310, 420, 560 kWh). Cumulative bill: Rs. 9,933.25 | Average units: 292.50 kWh | Surge anomalies flagged in March->April (+34.78%) and April->May (+35.48%).

#### Terminal Execution Screenshot:
![Case 1 Screenshot](screenshots/case_01_progressive_electricity_billing.png)

---

### Case Study 2: Retail Billing with Multiple Discount Rules
- **Problem**: Itemized billing for products across categories (Grocery: 5% GST, Electronics: 18% GST, Clothing: 12% GST). Applies tiered basket discounts: 5% for purchases > Rs. 3,000; 10% for purchases > Rs. 5,000; with a maximum concession cap of Rs. 1,000. Calculates net payable after discounts and category-specific taxes.
- **Sample Run**: Items: Basmati Rice (2 x Rs. 450, Grocery), Wireless Keyboard (1 x Rs. 1,800, Electronics), Cotton Shirt (2 x Rs. 1,200, Clothing). Subtotal = Rs. 5,100.00 | Tier 2 Discount (10%) = -Rs. 510.00 | Total Tax = Rs. 657.00 | Final Payable = Rs. 5,247.00.

#### Terminal Execution Screenshot:
![Case 2 Screenshot](screenshots/case_02_retail_billing.png)

---

### Case Study 3: Attendance Recovery Computation
- **Problem**: Determines whether a student meets the mandatory 75% university eligibility threshold across enrolled semester courses. For any deficient subject, uses an iterative convergence while-loop to calculate the minimum consecutive upcoming classes required to reach 75%, and assesses semester recovery feasibility against scheduled classes.
- **Sample Run**: Records: Python Programming (32/45 = 71.11%), Data Structures (24/40 = 60.00%), Digital Logic (38/44 = 86.36%). Analysis: Python requires 7 consecutive attendances (feasible, 15 classes remain); Data Structures requires 24 consecutive attendances (unfeasible condonation risk, only 20 classes remain).

#### Terminal Execution Screenshot:
![Case 3 Screenshot](screenshots/case_03_attendance_recovery.png)

---

### Case Study 4: ATM Transaction Sequence Simulation
- **Problem**: Simulates automated teller machine transactions sequentially against an account balance. Validates transaction rules: daily withdrawal limit of Rs. 20,000, transaction limit of Rs. 10,000, minimum account balance threshold of Rs. 500, positive non-zero amounts, and denial of overdraws. Produces an itemized audit ledger and final balance statement.
- **Sample Run**: Opening balance: Rs. 15,000.00. Processes deposit of Rs. 5,000, valid withdrawal of Rs. 4,000, invalid excess withdrawal of Rs. 12,000 (rejected: per-transaction limit), invalid overdraw of Rs. 18,000 (rejected: insufficient funds), and valid withdrawal of Rs. 2,500. Final balance: Rs. 13,500.00.

#### Terminal Execution Screenshot:
![Case 4 Screenshot](screenshots/case_04_atm_transaction_simulation.png)

---

### Case Study 5: Warehouse Inventory Reconciliation
- **Problem**: Reconciles warehouse inventory by comparing book stock (Opening + Inward - Outward) against physically counted stock across multiple SKUs. Flags shrinkage/theft and surplus discrepancies (bs(variance) >= 5 units), evaluates low-stock reorder thresholds, and calculates replenishment requirements to restore maximum storage capacity.
- **Sample Run**: 5 inventory lines audited (Laptops, Mouse, Keyboards, Monitors, Cables). Discrepancies detected: Mouse (-10 units, shrinkage alert), Monitors (-7 units, shrinkage alert), Cables (+12 units, surplus count). Reorder required for Mouse and Monitors.

#### Terminal Execution Screenshot:
![Case 5 Screenshot](screenshots/case_05_warehouse_inventory.png)

---

### Case Study 6: Student Performance Trend Analysis
- **Problem**: Evaluates sequential examination trends across multiple testing milestones (Mid-1, Mid-2, Pre-Final, Semester End) for student cohorts. Calculates net score delta, trajectory classification (Consistent Improver, Inconsistent, Declining), identifies consistently weak performance (<50 marks), and computes subject mastery statistics.
- **Sample Run**: 4 students tracked across 4 examination milestones. Identifies top performer (Priya Sharma: avg 89.25, Consistent Improver), flags declining student (Rahul Varma: -19 mark decline), and highlights weak subjects requiring remedial intervention.

#### Terminal Execution Screenshot:
![Case 6 Screenshot](screenshots/case_06_student_performance.png)

---

### Case Study 7: Student Timetable Conflict Detection
- **Problem**: Analyzes institutional lecture timetables represented as tuples (course_code, course_name, day, start_period, end_period, room, instructor, section). Detects pairwise schedule overlaps: classroom double-booking (
oom collision), instructor simultaneous scheduling (instructor collision), and student cohort overlap (section collision).
- **Sample Run**: Audits 6 schedule assignments across Monday and Tuesday. Identifies 2 critical scheduling conflicts: Room Lab-1 double-booked during Periods 2-3 on Monday, and Instructor Dr. K. Rao double-scheduled on Tuesday Period 2.

#### Terminal Execution Screenshot:
![Case 7 Screenshot](screenshots/case_07_timetable_conflicts.png)

---

### Case Study 8: Repeated Transaction Detection
- **Problem**: Financial fraud prevention system scanning bank transaction logs (tx_id, account_num, amount, timestamp_min, channel). Detects duplicate transactions (identical account, amount, and timestamp within a 5-minute window), identifies threshold violations (> Rs. 50,000 single transaction), and flags velocity bursts (>3 transactions within 15 minutes).
- **Sample Run**: Audits 7 transaction events. Flags suspicious duplicate debit pair (TXN-101 and TXN-103: Rs. 4,500 at identical minute 120), flags high-value transaction violation (TXN-104: Rs. 75,000), and issues risk summary.

#### Terminal Execution Screenshot:
![Case 8 Screenshot](screenshots/case_08_repeated_transactions.png)

---

### Case Study 9: Student Marks Matrix Analysis
- **Problem**: Processes a 2D matrix (nested list) of student examination marks across core subjects. Computes row-wise student aggregates, percentages, and performance grades (Distinction >=75%, First Class >=60%, Second Class >=50%, Fail <40%). Computes column-wise subject averages, identifies global highest and lowest marks, top ranker, and detects subjects with critically low average performance.
- **Sample Run**: 5 students across 4 subjects (Mathematics, Python, Digital Logic, English). Class Average: 73.15% | Top Performer: Sneha Reddy (Total: 366/400, 91.50%, Grade A+) | Weak Subject: Mathematics (Lowest average: 65.60%).

#### Terminal Execution Screenshot:
![Case 9 Screenshot](screenshots/case_09_marks_matrix.png)

---

### Case Study 10: Tuple-Based Product Catalogue Audit
- **Problem**: Manages and audits an immutable e-commerce product catalogue stored as tuples (product_id, name, category, price, stock, reorder_level). Validates record integrity (data types, positive pricing, non-negative stock), computes category-wise and total inventory valuation, identifies stock-out risks (stock <= reorder_level), and generates supplier replenishment purchase requisitions.
- **Sample Run**: Audits 6 catalogue items across Hardware, Electronics, and Stationery. Total Catalogue Valuation: Rs. 1,643,500.00 | Replenishment Alerts: 2 items at or below reorder threshold (Hard Drives: stock 8 vs threshold 10; Ergonomic Chairs: stock 5 vs threshold 10). Reorder purchase requisition computed at Rs. 97,000.00.

#### Terminal Execution Screenshot:
![Case 10 Screenshot](screenshots/case_10_product_catalogue_audit.png)

---

## Testing and Verification

- **Terminal Execution Verification**: The primary sample run for every case study has been executed in the Python 3.13 terminal environment, with execution outputs and screenshots captured and documented in outputs/ and screenshots/.
- **Extended Test Matrices**: Additional test cases, edge cases, and boundary conditions (including slab transitions, discount caps, attendance convergence limits, and timetable interval adjacencies) are documented in [docs/test_cases.md](docs/test_cases.md).
- **Formal Algorithms & Flowcharts**: Complete step-by-step algorithms and pseudocode are documented in [docs/algorithms_and_pseudocode.md](docs/algorithms_and_pseudocode.md), with matching Mermaid diagrams in [docs/flowcharts.md](docs/flowcharts.md).
- **Mathematical Accuracy**: Calculations across all 10 programs—including progressive energy charges, surcharge and rebate deductions, invoice totals, and statistical matrix averages—have been verified against manual ground truth.

---

## Learning Outcomes

1. **Algorithmic Problem Decomposition**: Translating real-world operational challenges into structured computational procedures prior to implementation.
2. **Control Flow Mastery**: Implementing complex branching logic with multi-way conditionals (if-elif-else) and edge boundary guards.
3. **Appropriate Data Structure Selection**: Selecting between linear lists, nested 2D matrices, and immutable tuples depending on problem constraints and data semantics.
4. **Iterative Convergence & Search**: Applying definite (or) and indefinite (while) loops for search, accumulation, pairwise comparison, and threshold convergence.
5. **Formatted Output Generation**: Producing clean, human-readable tabular reports, financial invoices, and audit summaries using Python string formatting techniques.

---

## Author and Academic Details

- **Student Name**: [ENTER YOUR FULL NAME]
- **Roll Number**: [ENTER YOUR ROLL NUMBER]
- **Branch**: Computer Science and Engineering (CSE)
- **Section**: [ENTER YOUR SECTION]
- **Course**: Python Programming
- **Institution**: Dr. RVR & NRI Institute of Technology
- **Assignment Report**: Consolidated PDF report available in [
eport/assignment_report.pdf](report/assignment_report.pdf)
