# Case Study 01: Progressive Electricity Billing - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-01-A | Normal Input (Tier 1 with Green Rebate) | Month: January, Units: 95 kWh | Energy Charge: Rs. 237.50, Fixed: Rs. 75.00, Surcharge: Rs. 0.00, Rebate: Rs. 6.25 (2%), Net Bill: Rs. 306.25 | Energy Charge: Rs. 237.50, Fixed: Rs. 75.00, Surcharge: Rs. 0.00, Rebate: Rs. 6.25, Net Bill: Rs. 306.25 | **PASS** |
| TC-01-B | Alternate Input (Tier 3 with 5% Peak Surcharge) | Month: April, Units: 310 kWh | Energy Charge: Rs. 1197.00, Fixed: Rs. 75.00, Surcharge: Rs. 59.85, Rebate: Rs. 0.00, Net Bill: Rs. 1331.85 | Energy Charge: Rs. 1197.00, Fixed: Rs. 75.00, Surcharge: Rs. 59.85, Rebate: Rs. 0.00, Net Bill: Rs. 1331.85 | **PASS** |
| TC-01-C | Boundary & Anomaly Input (>25% Month-over-Month Surge) | March (230 kWh) -> April (310 kWh); % Change = +34.78% | Month-over-month increase of 34.78% flagged with 'HIGH INCREASE ANOMALY (>25%)' | Units Change: +80.0 kWh (+34.78%) -> !! HIGH INCREASE ANOMALY (>25%) !! | **PASS** |
