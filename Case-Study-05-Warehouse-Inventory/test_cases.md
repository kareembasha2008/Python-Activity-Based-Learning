# Case Study 05: Warehouse Inventory Reconciliation - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-05-A | Normal Balanced Inventory with Adequate Stock | SKU-102 (Stainless Screws): Open 1200, In 500, Out 800, Physical 900, Reorder 500, Max 1500 | Expected: 900, Discrepancy: 0 (BALANCED), Reorder: ADEQUATE | SKU-102 | Exp: 900 | Phys: 900 | Diff: +0 | Status: BALANCED | Replenishment: ADEQUATE | **PASS** |
| TC-05-B | Inventory Shrinkage triggering Replenishment Reorder | SKU-103 (Hydraulic Seals): Open 300, In 150, Out 250, Physical 185, Reorder 200, Max 400 | Expected: 200, Physical: 185 -> Shrinkage: -15 units. Physical 185 <= 200 -> Reorder 215 units | SKU-103 | Exp: 200 | Phys: 185 | Diff: -15 | Status: SHRINKAGE | Replenishment: REORDER (215 units) | **PASS** |
| TC-05-C | Unlogged Surplus Stock Detection | SKU-104 (Drive Belts): Open 150, In 80, Out 110, Physical 130 | Expected: 120, Physical: 130 -> Surplus: +10 units | SKU-104 | Exp: 120 | Phys: 130 | Diff: +10 | Status: SURPLUS / UNLOGGED | **PASS** |
