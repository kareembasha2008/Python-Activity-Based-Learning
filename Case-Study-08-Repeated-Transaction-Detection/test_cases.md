# Case Study 08: Repeated Transaction Detection - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-08-A | Duplicate Replay Detection within 2 minutes | TXN-701: ACC-1004, Rs. 4500 at min 12; TXN-702: ACC-1004, Rs. 4500 at min 14 | TXN-702 flagged as Potential Duplicate Replay with TXN-701 within 2 mins. | TXN-702 | ACC-1004 | 4500.00 | HIGH | Potential Duplicate Replay with TXN-701 within 2 min(s) | **PASS** |
| TC-08-B | High-Value Transaction Threshold | TXN-703: ACC-2099, Rs. 75,000 at min 25 | Flagged as High-Value Transaction exceeding Rs. 50,000 threshold. | TXN-703 | ACC-2099 | 75000.00 | HIGH | High-Value Transaction (Rs. 75,000.00 >= Rs. 50,000) | **PASS** |
| TC-08-C | Velocity Anomaly Burst (>3 transactions in 10 minutes) | ACC-5520 executes 4 transactions at minutes 40, 42, 45, and 48 | TXN-708 flagged with Critical Severity for Velocity Burst Anomaly (4 txns in 8 mins). | TXN-708 | ACC-5520 | 3500.00 | CRITICAL | Velocity Anomaly: 4 transactions within 10-min window | **PASS** |
