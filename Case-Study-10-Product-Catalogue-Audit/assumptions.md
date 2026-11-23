# Case Study 10: Tuple-Based Product Catalogue Audit - Assumptions and Constraints

## Assumptions & Operational Rules

- Each product is an immutable 6-element tuple: (ProductID, Name, Category, UnitPrice, StockQty, ReorderLevel).
- Authorized categories are: HARDWARE, ELECTRONICS, STATIONERY, FURNITURE.
- UnitPrice must be positive; StockQty and ReorderLevel must be non-negative integers.
