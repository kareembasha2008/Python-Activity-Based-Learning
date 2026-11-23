# Case Study 02: Retail Billing with Multiple Discount Rules - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-02-A | Normal Cart below 2000 per-item threshold | Olive Oil (G, Rs. 850 x 2 = 1700), Fitness Band (E, Rs. 1950 x 1 = 1950). Cart Base: Rs. 3650 | Item discounts = 0. Cart Base < 5000 -> Cart discount = 0. Tax: Grocery 5%, Electronics 18%. | Item discounts: Rs. 0.00, Cart discount: Rs. 0.00, Total Tax: Rs. 436.00, Grand Total: Rs. 4086.00 | **PASS** |
| TC-02-B | Cart triggering 5% item discount and 10% cart discount | Basmati Rice (G, Rs. 1200 x 2 = 2400 > 2000 -> 120 disc), Shirt (C, Rs. 1400 x 2 = 2800 > 2000 -> 140 disc), Total Base: Rs. 5200 | Item discounts: Rs. 260. Cart > 5000 -> 10% on remaining. Total discount within 1500 cap. | Item discounts: Rs. 260.00, Cart discount: Rs. 494.00, Net discount: Rs. 754.00, Cap applied: No | **PASS** |
| TC-02-C | High-Value Basket triggering Maximum Concession Cap (Rs. 1500) | Basket base Rs. 11,650 with computed discount Rs. 1982.50 | Discount capped at Rs. 1500.00 maximum concession limit. | Total Computed Discount: Rs. 1982.50 -> Net Discount Allowed: Rs. 1500.00 (Capped) | **PASS** |
