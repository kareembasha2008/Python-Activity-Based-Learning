# Case Study 02: Retail Billing with Multiple Discount Rules - Structured Pseudocode

```text
BEGIN Retail_Billing_System
    MAX_CONCESSION_CAP = 1500.0
    INPUT items_list (name, category, price, qty)
    cart_base = 0.0
    total_item_disc = 0.0

    FOR EACH item IN items_list DO:
        subtotal = item.price * item.qty
        cart_base = cart_base + subtotal
        
        IF subtotal > 2000.0 THEN
            item_disc = 0.05 * subtotal
        ELSE
            item_disc = 0.0
        END IF
        total_item_disc = total_item_disc + item_disc
        
        tax_rate = GET_TAX_RATE(item.category)
        line_tax = (tax_rate / 100) * (subtotal - item_disc)
        accumulate total_tax
    END FOR

    IF cart_base > 10000.0 THEN
        cart_disc = 0.15 * (cart_base - total_item_disc)
    ELSE IF cart_base > 5000.0 THEN
        cart_disc = 0.10 * (cart_base - total_item_disc)
    ELSE
        cart_disc = 0.0
    END IF

    prelim_disc = total_item_disc + cart_disc
    IF prelim_disc > MAX_CONCESSION_CAP THEN
        final_disc = MAX_CONCESSION_CAP
    ELSE
        final_disc = prelim_disc
    END IF

    grand_total = cart_base - final_disc + total_tax
    OUTPUT itemized_invoice, summary, grand_total
END
```
