# Case Study 10: Tuple-Based Product Catalogue Audit - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-10-A | Valid Product Tuple with Adequate Stock | ('PRD-102', 'Wireless Optical Mouse', 'ELECTRONICS', 650.0, 80, 25) | Valid record, Valuation: Rs. 52,000.00, Reorder: Adequate (Stock 80 > 25) | PRD-102 | Wireless Optical Mouse | ELECTRONICS | 650.00 | Stock: 80 | Value: Rs. 52000.00 | Adequate | **PASS** |
| TC-10-B | Valid Product Tuple with Replenishment Deficit | ('PRD-101', 'Ergonomic Office Chair', 'FURNITURE', 4500.0, 15, 20) | Valid record, Stock 15 <= Reorder 20 -> Trigger Reorder Alert with Deficit = 5 units | PRD-101 | Ergonomic Office Chair | Stock (15) <= Threshold (20) | Immediate Deficit: 5 units | **PASS** |
| TC-10-C | Quarantined Invalid Tuples Detection | ('INVALID-99', ...), ('PRD-108', ..., Price: -1200), ('PRD-109', ..., Category: 'COSMETICS') | All 3 invalid tuples identified, rejected, and quarantined with explicit reasons. | Detected and quarantined 3 malformed tuples: Malformed PID, Invalid Price, Unrecognized Category | **PASS** |
