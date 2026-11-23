# Case Study 02: Retail Billing with Multiple Discount Rules - Algorithm

## Step-by-Step Algorithm

1. Start and input product tuples containing (Name, Category, Price, Quantity).
2. For each product, compute item subtotal = Price * Quantity.
3. If subtotal > 2000.0, compute item discount = 5% of subtotal; otherwise 0.
4. Determine tax percentage based on category ('G' -> 5%, 'C' -> 12%, 'E' -> 18%).
5. Compute taxable line amount = subtotal - item discount, and compute line tax.
6. Accumulate cart base total and total item-level discounts.
7. Evaluate cart total against thresholds: >10000 yields 15% discount, >5000 yields 10% discount.
8. Compute preliminary total discount = item discounts + cart discount.
9. If preliminary total discount > Rs. 1500, cap final discount at Rs. 1500.
10. Compute grand total = cart base - final discount + total taxes, print itemized invoice, and end.
