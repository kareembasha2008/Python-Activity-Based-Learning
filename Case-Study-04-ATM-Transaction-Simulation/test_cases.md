# Case Study 04: ATM Transaction Sequence Simulation - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-04-A | Normal Valid Deposit and Withdrawal Sequence | Balance: 20000 -> Deposit 5000 -> Withdrawal 8000 | Deposit accepted (Bal: 25000), Withdrawal accepted (Bal: 17000, Daily Withdrawn: 8000) | TXN-101 (Deposit 5000): SUCCESS Bal: 25000.00; TXN-102 (Withdrawal 8000): SUCCESS Bal: 17000.00 | **PASS** |
| TC-04-B | Single Limit and Non-Multiple Denomination Rejection | Withdrawal 12000 (>10k limit), Withdrawal 450 (non-multiple of 100) | Both rejected with explicit policy reason; balance unchanged. | TXN-103: REJECTED (Exceeds single txn limit); TXN-104: REJECTED (Invalid denomination) | **PASS** |
| TC-04-C | Daily Limit Breach and Minimum Balance Violation | Cumulative withdrawal exceeding 25000; Withdrawal leaving balance < 1000 | Rejected with 'Exceeds daily limit' and 'Violates minimum balance rule' | TXN-106: REJECTED (Exceeds daily limit); TXN-107: REJECTED (Violates minimum balance rule) | **PASS** |
