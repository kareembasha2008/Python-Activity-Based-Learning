# Case Study 10: Tuple-Based Product Catalogue Audit
**Reference:** Case Study 49 from College Circular (100 Case Studies)

## Problem Statement

E-commerce platforms and inventory management databases rely on immutable catalogue records to ensure data integrity during parallel read operations. In Python, master inventory records can be robustly represented as immutable tuples: `(ProductID, Name, Category, UnitPrice, StockQty, ReorderLevel)`.

Prior to financial inventory valuation and stock replenishment workflows, an automated catalogue audit system must:
1. Validate catalogue tuples against strict structural rules (Product ID format, non-negative stock quantities, positive prices, authorized categories).
2. Compute the cumulative inventory asset valuation for all valid catalogue items: `Sum(UnitPrice * StockQty)`.
3. Generate category-wise asset distribution breakdowns.
4. Detect items requiring urgent stock replenishment where `StockQty <= ReorderLevel` and compute immediate stock deficits.
