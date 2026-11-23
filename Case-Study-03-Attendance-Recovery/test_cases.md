# Case Study 03: Attendance Recovery Computation - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-03-A | Deficit with Feasible Recovery | Python Programming: Held: 50, Attended: 32 (64.0%), Target: 75%, Remaining: 20 | Needs 22 consecutive classes to reach 75%. Feasible check: 22 > 20 -> Critical | Current: 64.00% | Target: 75.0% | Needed: 22 | Remaining: 20 | Feasible: False | **PASS** |
| TC-03-B | Satisfactory Attendance with Bunk Allowance | Data Structures: Held: 45, Attended: 39 (86.67%), Target: 75%, Remaining: 20 | Eligible. Safe to miss up to 7 future classes without dropping below 75%. | Current: 86.67% | Status: ELIGIBLE | Safe to miss: 7 classes | **PASS** |
| TC-03-C | Exact Boundary Condition (75.0%) | Computer Organization: Held: 48, Attended: 36 (75.00%), Target: 75% | Eligible. Safe absence allowance = 0 classes (must maintain current ratio). | Current: 75.00% | Status: ELIGIBLE | Safe to miss: 0 classes | **PASS** |
