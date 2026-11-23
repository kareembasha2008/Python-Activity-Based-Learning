# Case Study 10: Tuple-Based Product Catalogue Audit - Structured Pseudocode

```text
BEGIN Tuple_Product_Catalogue_Audit
    VALID_CATEGORIES = ["HARDWARE", "ELECTRONICS", "STATIONERY", "FURNITURE"]
    INPUT catalogue_tuples
    total_val = 0.0

    FOR EACH item IN catalogue_tuples DO:
        (pid, name, cat, price, stock, reorder) = item
        errors = []
        
        IF NOT STARTS_WITH(pid, "PRD") OR LENGTH(pid) < 6 THEN
            errors.APPEND("Invalid PID format")
        END IF
        IF price <= 0 THEN
            errors.APPEND("Price must be > 0")
        END IF
        IF stock < 0 OR reorder < 0 THEN
            errors.APPEND("Stock and reorder must be >= 0")
        END IF
        IF cat NOT IN VALID_CATEGORIES THEN
            errors.APPEND("Unrecognized category")
        END IF
        
        IF LENGTH(errors) > 0 THEN
            QUARANTINE_RECORD(item, errors)
        ELSE
            item_val = price * stock
            total_val = total_val + item_val
            
            IF stock <= reorder THEN
                deficit = reorder - stock
                FLAG_REPLENISHMENT(pid, name, stock, reorder, deficit)
            END IF
            ADD_VALID_AUDIT(item, item_val)
        END IF
    END FOR
    OUTPUT audit_statement, total_val, category_breakdown, quarantine_log
END
```
