# Case Study 10: Tuple-Based Product Catalogue Audit - Algorithm

## Step-by-Step Algorithm

1. Start and input master catalogue tuples: (PID, Name, Category, Price, Stock, Reorder).
2. Initialize valid_records = [], invalid_records = [], reorder_records = [], total_valuation = 0.0.
3. For each product tuple:
4.   Unpack tuple elements.
5.   Validate PID starts with 'PRD' and length >= 6.
6.   Validate Price > 0.
7.   Validate Stock >= 0 and Reorder >= 0.
8.   Validate Category is in authorized list.
9.   If any validation fails: Append tuple and reasons to invalid_records.
10.   If valid:
11.     Compute item valuation = Price * Stock and add to total_valuation.
12.     Update category_valuation accumulator.
13.     If Stock <= Reorder: Flag replenishment alert and compute deficit = Reorder - Stock.
14. Output verified catalogue audit, inventory valuation breakdown, replenishment alerts, and quarantine report.
