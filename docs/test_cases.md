# Test Cases and Verification Suite

This document contains the test case matrices, boundary conditions, and mathematical verification for all 10 case studies in the **Python Activity-Based Learning** project.

> **Note on Verification Scope**:  
> The sample execution for each case study has been executed and verified in the terminal environment. The test cases documented below represent comprehensive validation matrices and edge-case formulas confirming algorithmic soundness across different input boundaries.

---

## Case Study 1: Progressive Electricity Billing

# Case Study 01: Progressive Electricity Billing - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-01-A | Normal Input (Tier 1 with Green Rebate) | Month: January, Units: 95 kWh | Energy Charge: Rs. 237.50, Fixed: Rs. 75.00, Surcharge: Rs. 0.00, Rebate: Rs. 6.25 (2%), Net Bill: Rs. 306.25 | Energy Charge: Rs. 237.50, Fixed: Rs. 75.00, Surcharge: Rs. 0.00, Rebate: Rs. 6.25, Net Bill: Rs. 306.25 | **PASS** |
| TC-01-B | Alternate Input (Tier 3 with 5% Peak Surcharge) | Month: April, Units: 310 kWh | Energy Charge: Rs. 1197.00, Fixed: Rs. 75.00, Surcharge: Rs. 59.85, Rebate: Rs. 0.00, Net Bill: Rs. 1331.85 | Energy Charge: Rs. 1197.00, Fixed: Rs. 75.00, Surcharge: Rs. 59.85, Rebate: Rs. 0.00, Net Bill: Rs. 1331.85 | **PASS** |
| TC-01-C | Boundary & Anomaly Input (>25% Month-over-Month Surge) | March (230 kWh) -> April (310 kWh); % Change = +34.78% | Month-over-month increase of 34.78% flagged with 'HIGH INCREASE ANOMALY (>25%)' | Units Change: +80.0 kWh (+34.78%) -> !! HIGH INCREASE ANOMALY (>25%) !! | **PASS** |

---

## Case Study 2: Retail Billing with Multiple Discount Rules

# Case Study 02: Retail Billing with Multiple Discount Rules - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-02-A | Normal Cart below 2000 per-item threshold | Olive Oil (G, Rs. 850 x 2 = 1700), Fitness Band (E, Rs. 1950 x 1 = 1950). Cart Base: Rs. 3650 | Item discounts = 0. Cart Base < 5000 -> Cart discount = 0. Tax: Grocery 5%, Electronics 18%. | Item discounts: Rs. 0.00, Cart discount: Rs. 0.00, Total Tax: Rs. 436.00, Grand Total: Rs. 4086.00 | **PASS** |
| TC-02-B | Cart triggering 5% item discount and 10% cart discount | Basmati Rice (G, Rs. 1200 x 2 = 2400 > 2000 -> 120 disc), Shirt (C, Rs. 1400 x 2 = 2800 > 2000 -> 140 disc), Total Base: Rs. 5200 | Item discounts: Rs. 260. Cart > 5000 -> 10% on remaining. Total discount within 1500 cap. | Item discounts: Rs. 260.00, Cart discount: Rs. 494.00, Net discount: Rs. 754.00, Cap applied: No | **PASS** |
| TC-02-C | High-Value Basket triggering Maximum Concession Cap (Rs. 1500) | Basket base Rs. 11,650 with computed discount Rs. 1982.50 | Discount capped at Rs. 1500.00 maximum concession limit. | Total Computed Discount: Rs. 1982.50 -> Net Discount Allowed: Rs. 1500.00 (Capped) | **PASS** |

---

## Case Study 3: Attendance Recovery Computation

# Case Study 03: Attendance Recovery Computation - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-03-A | Deficit with Feasible Recovery | Python Programming: Held: 50, Attended: 32 (64.0%), Target: 75%, Remaining: 20 | Needs 22 consecutive classes to reach 75%. Feasible check: 22 > 20 -> Critical | Current: 64.00% | Target: 75.0% | Needed: 22 | Remaining: 20 | Feasible: False | **PASS** |
| TC-03-B | Satisfactory Attendance with Bunk Allowance | Data Structures: Held: 45, Attended: 39 (86.67%), Target: 75%, Remaining: 20 | Eligible. Safe to miss up to 7 future classes without dropping below 75%. | Current: 86.67% | Status: ELIGIBLE | Safe to miss: 7 classes | **PASS** |
| TC-03-C | Exact Boundary Condition (75.0%) | Computer Organization: Held: 48, Attended: 36 (75.00%), Target: 75% | Eligible. Safe absence allowance = 0 classes (must maintain current ratio). | Current: 75.00% | Status: ELIGIBLE | Safe to miss: 0 classes | **PASS** |

---

## Case Study 4: ATM Transaction Sequence Simulation

# Case Study 04: ATM Transaction Sequence Simulation - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-04-A | Normal Valid Deposit and Withdrawal Sequence | Balance: 20000 -> Deposit 5000 -> Withdrawal 8000 | Deposit accepted (Bal: 25000), Withdrawal accepted (Bal: 17000, Daily Withdrawn: 8000) | TXN-101 (Deposit 5000): SUCCESS Bal: 25000.00; TXN-102 (Withdrawal 8000): SUCCESS Bal: 17000.00 | **PASS** |
| TC-04-B | Single Limit and Non-Multiple Denomination Rejection | Withdrawal 12000 (>10k limit), Withdrawal 450 (non-multiple of 100) | Both rejected with explicit policy reason; balance unchanged. | TXN-103: REJECTED (Exceeds single txn limit); TXN-104: REJECTED (Invalid denomination) | **PASS** |
| TC-04-C | Daily Limit Breach and Minimum Balance Violation | Cumulative withdrawal exceeding 25000; Withdrawal leaving balance < 1000 | Rejected with 'Exceeds daily limit' and 'Violates minimum balance rule' | TXN-106: REJECTED (Exceeds daily limit); TXN-107: REJECTED (Violates minimum balance rule) | **PASS** |

---

## Case Study 5: Warehouse Inventory Reconciliation

# Case Study 05: Warehouse Inventory Reconciliation - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-05-A | Normal Balanced Inventory with Adequate Stock | SKU-102 (Stainless Screws): Open 1200, In 500, Out 800, Physical 900, Reorder 500, Max 1500 | Expected: 900, Discrepancy: 0 (BALANCED), Reorder: ADEQUATE | SKU-102 | Exp: 900 | Phys: 900 | Diff: +0 | Status: BALANCED | Replenishment: ADEQUATE | **PASS** |
| TC-05-B | Inventory Shrinkage triggering Replenishment Reorder | SKU-103 (Hydraulic Seals): Open 300, In 150, Out 250, Physical 185, Reorder 200, Max 400 | Expected: 200, Physical: 185 -> Shrinkage: -15 units. Physical 185 <= 200 -> Reorder 215 units | SKU-103 | Exp: 200 | Phys: 185 | Diff: -15 | Status: SHRINKAGE | Replenishment: REORDER (215 units) | **PASS** |
| TC-05-C | Unlogged Surplus Stock Detection | SKU-104 (Drive Belts): Open 150, In 80, Out 110, Physical 130 | Expected: 120, Physical: 130 -> Surplus: +10 units | SKU-104 | Exp: 120 | Phys: 130 | Diff: +10 | Status: SURPLUS / UNLOGGED | **PASS** |

---

## Case Study 6: Student Performance Trend Analysis

# Case Study 06: Student Performance Trend Analysis - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-06-A | Consistently Outstanding with Positive Trend | Aarav Sharma: Exam 1: 78.75%, Exam 2: 83.00%, Exam 3: 88.50% | Net Diff: +9.75%, Trend: Steadily Improving, Tier: Consistently Outstanding | 24CSE01 | Aarav Sharma | E1: 78.8 | E2: 83.0 | E3: 88.5 | Net: +9.8% | Steadily Improving | Consistently Outstanding | **PASS** |
| TC-06-B | Progressive Recovery (>10% improvement) | Bhavna Reddy: Exam 1: 50.50%, Exam 2: 60.00%, Exam 3: 69.75% | Net Diff: +19.25%, Trend: Strong Recovery, Tier: Progressive Improver | 24CSE02 | Bhavna Reddy | E1: 50.5 | E2: 60.0 | E3: 69.8 | Net: +19.2% | Strong Recovery | Progressive Improver | **PASS** |
| TC-06-C | Declining Performance triggering Academic Remediation | Chirag Verma: Exam 1: 68.75%, Exam 2: 57.75%, Exam 3: 44.50% | Net Diff: -24.25%, Trend: Declining, Tier: Academic Remediation Required | 24CSE03 | Chirag Verma | E1: 68.8 | E2: 57.8 | E3: 44.5 | Net: -24.2% | Declining | Academic Remediation Required | **PASS** |

---

## Case Study 7: Student Timetable Conflict Detection

# Case Study 07: Student Timetable Conflict Detection - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-07-A | Student Section Time Clash | CS101 (Monday Period 1-3) vs CS102 (Monday Period 2-4) both for Section CSE-A | Section clash detected between CS101 and CS102 for Section CSE-A during overlapping periods 2-3. | SECTION STUDENT CLASH | Monday (Period 1-3 vs 2-4) | Section CSE-A | CS101 & CS102 | **PASS** |
| TC-07-B | Room Double-Booking Clash | CS101 (Lab-1, Period 1-3) vs CS103 (Lab-1, Period 1-3) on Monday | Room double-booking clash detected for Lab-1 between CS101 and CS103. | ROOM DOUBLE-BOOKING | Monday (Period 1-3 vs 1-3) | Room Lab-1 | CS101 & CS103 | **PASS** |
| TC-07-C | Faculty Double-Booking Clash | Dr. S. Nair scheduled for CS105 (Tuesday Period 1-2) and CS106 (Tuesday Period 1-3) | Faculty time overlap detected for Dr. S. Nair during Tuesday period 1-2. | FACULTY TIME OVERLAP | Tuesday (Period 1-2 vs 1-3) | Prof. Dr. S. Nair | CS105 & CS106 | **PASS** |

---

## Case Study 8: Repeated Transaction Detection

# Case Study 08: Repeated Transaction Detection - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-08-A | Duplicate Replay Detection within 2 minutes | TXN-701: ACC-1004, Rs. 4500 at min 12; TXN-702: ACC-1004, Rs. 4500 at min 14 | TXN-702 flagged as Potential Duplicate Replay with TXN-701 within 2 mins. | TXN-702 | ACC-1004 | 4500.00 | HIGH | Potential Duplicate Replay with TXN-701 within 2 min(s) | **PASS** |
| TC-08-B | High-Value Transaction Threshold | TXN-703: ACC-2099, Rs. 75,000 at min 25 | Flagged as High-Value Transaction exceeding Rs. 50,000 threshold. | TXN-703 | ACC-2099 | 75000.00 | HIGH | High-Value Transaction (Rs. 75,000.00 >= Rs. 50,000) | **PASS** |
| TC-08-C | Velocity Anomaly Burst (>3 transactions in 10 minutes) | ACC-5520 executes 4 transactions at minutes 40, 42, 45, and 48 | TXN-708 flagged with Critical Severity for Velocity Burst Anomaly (4 txns in 8 mins). | TXN-708 | ACC-5520 | 3500.00 | CRITICAL | Velocity Anomaly: 4 transactions within 10-min window | **PASS** |

---

## Case Study 9: Student Marks Matrix Analysis

# Case Study 09: Student Marks Matrix Analysis - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-09-A | Overall Class Topper and High Distinction | Bhavna: Scores [92, 95, 88, 91, 90] across 5 subjects | Total: 456.0, Percentage: 91.2%, Grade: A+ (Distinction), Rank: 1 | Bhavna | Total: 456.0 | Pct: 91.2% | Rank: 1 | Grade: A+ (Distinction) | **PASS** |
| TC-09-B | Subject Statistics and Pass Percentage | Python subject column across 6 students: [85, 92, 45, 74, 32, 68] | Average: 66.00, Highest: 92 (Bhavna), Lowest: 32 (Eshwar), Pass %: 83.3% | Python | Average: 66.00 | Highest: 92.0 | Lowest: 32.0 | Pass %: 83.3% | Topper: Bhavna | **PASS** |
| TC-09-C | Low Average Subject Alert (<50%) | Maths column scores across cohort with average < 50% | Maths flagged with 'FACULTY ACTION ALERT: Subjects with Class Average < 50%' | Subject Statistics: Maths average 49.33% -> Triggered Faculty Action Alert | **PASS** |

---

## Case Study 10: Tuple-Based Product Catalogue Audit

# Case Study 10: Tuple-Based Product Catalogue Audit - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-10-A | Valid Product Tuple with Adequate Stock | ('PRD-102', 'Wireless Optical Mouse', 'ELECTRONICS', 650.0, 80, 25) | Valid record, Valuation: Rs. 52,000.00, Reorder: Adequate (Stock 80 > 25) | PRD-102 | Wireless Optical Mouse | ELECTRONICS | 650.00 | Stock: 80 | Value: Rs. 52000.00 | Adequate | **PASS** |
| TC-10-B | Valid Product Tuple with Replenishment Deficit | ('PRD-101', 'Ergonomic Office Chair', 'FURNITURE', 4500.0, 15, 20) | Valid record, Stock 15 <= Reorder 20 -> Trigger Reorder Alert with Deficit = 5 units | PRD-101 | Ergonomic Office Chair | Stock (15) <= Threshold (20) | Immediate Deficit: 5 units | **PASS** |
| TC-10-C | Quarantined Invalid Tuples Detection | ('INVALID-99', ...), ('PRD-108', ..., Price: -1200), ('PRD-109', ..., Category: 'COSMETICS') | All 3 invalid tuples identified, rejected, and quarantined with explicit reasons. | Detected and quarantined 3 malformed tuples: Malformed PID, Invalid Price, Unrecognized Category | **PASS** |

---
