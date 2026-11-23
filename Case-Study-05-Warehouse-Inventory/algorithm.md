# Case Study 05: Warehouse Inventory Reconciliation - Algorithm

## Step-by-Step Algorithm

1. Start and input product tuples: (SKU, Name, Opening, Incoming, Dispatched, Physical, ReorderLevel, MaxCapacity).
2. For each product record:
3.   Calculate Expected Closing Stock = Opening + Incoming - Dispatched.
4.   Calculate Discrepancy = Physical Stock - Expected Closing Stock.
5.   If Discrepancy < 0: Classify as 'SHRINKAGE / LOSS' and add to total shrinkage.
6.   If Discrepancy > 0: Classify as 'SURPLUS / UNLOGGED' and add to total surplus.
7.   If Discrepancy == 0: Classify as 'BALANCED'.
8.   Check if Physical Stock <= ReorderLevel:
9.     If True: Set Reorder Flag and compute Units to Order = MaxCapacity - Physical Stock.
10.     If False: Set Reorder Flag = 'ADEQUATE'.
11. Format and output reconciliation statement, cumulative shrinkage, and total replenishment requirements.
