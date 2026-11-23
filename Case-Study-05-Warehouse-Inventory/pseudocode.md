# Case Study 05: Warehouse Inventory Reconciliation - Structured Pseudocode

```text
BEGIN Warehouse_Inventory_Reconciliation
    INPUT inventory_records (code, name, opening, incoming, dispatched, physical, reorder_lvl, max_cap)
    total_shrinkage = 0
    total_surplus = 0
    total_reorder = 0

    FOR EACH product IN inventory_records DO:
        expected = product.opening + product.incoming - product.dispatched
        discrepancy = product.physical - expected
        
        IF discrepancy < 0 THEN
            status = "SHRINKAGE / LOSS"
            total_shrinkage = total_shrinkage + ABS(discrepancy)
        ELSE IF discrepancy > 0 THEN
            status = "SURPLUS / UNLOGGED"
            total_surplus = total_surplus + discrepancy
        ELSE
            status = "BALANCED"
        END IF
        
        IF product.physical <= product.reorder_lvl THEN
            order_qty = product.max_cap - product.physical
            reorder_status = "REORDER (" + order_qty + " units)"
            total_reorder = total_reorder + order_qty
        ELSE
            reorder_status = "ADEQUATE"
        END IF
        
        OUTPUT product.code, product.name, expected, product.physical, discrepancy, status, reorder_status
    END FOR
    OUTPUT total_shrinkage, total_surplus, total_reorder
END
```
