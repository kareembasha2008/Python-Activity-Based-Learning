# Case Study 09: Student Marks Matrix Analysis - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-09-A | Overall Class Topper and High Distinction | Bhavna: Scores [92, 95, 88, 91, 90] across 5 subjects | Total: 456.0, Percentage: 91.2%, Grade: A+ (Distinction), Rank: 1 | Bhavna | Total: 456.0 | Pct: 91.2% | Rank: 1 | Grade: A+ (Distinction) | **PASS** |
| TC-09-B | Subject Statistics and Pass Percentage | Python subject column across 6 students: [85, 92, 45, 74, 32, 68] | Average: 66.00, Highest: 92 (Bhavna), Lowest: 32 (Eshwar), Pass %: 83.3% | Python | Average: 66.00 | Highest: 92.0 | Lowest: 32.0 | Pass %: 83.3% | Topper: Bhavna | **PASS** |
| TC-09-C | Low Average Subject Alert (<50%) | Maths column scores across cohort with average < 50% | Maths flagged with 'FACULTY ACTION ALERT: Subjects with Class Average < 50%' | Subject Statistics: Maths average 49.33% -> Triggered Faculty Action Alert | **PASS** |
