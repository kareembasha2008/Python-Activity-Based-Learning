"""
Case Study 02: Retail Billing with Multiple Discount Rules
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def get_category_tax(category):
    """
    Returns tax percentage based on category:
      G: Groceries (5%)
      E: Electronics (18%)
      C: Clothing (12%)
    """
    cat = category.upper()
    if cat == 'G':
        return 5.0
    elif cat == 'E':
        return 18.0
    elif cat == 'C':
        return 12.0
    else:
        return 10.0  # General default tax


def calculate_retail_bill(items):
    """
    Processes itemized purchases with:
    - Item threshold discount: 5% if item subtotal > Rs. 2000
    - Store-wide cart discount:
        Cart Base > 5000: 10%
        Cart Base > 10000: 15%
    - Maximum concession limit (cap): Total discount <= Rs. 1500.00
    """
    item_details = []
    cart_base_total = 0.0
    total_item_discounts = 0.0

    for item in items:
        name, category, price, qty = item
        subtotal = price * qty
        cart_base_total += subtotal

        # Item-level threshold discount
        item_discount = 0.0
        if subtotal > 2000.0:
            item_discount = 0.05 * subtotal

        total_item_discounts += item_discount
        tax_rate = get_category_tax(category)
        taxable_amt = subtotal - item_discount
        tax_amt = (tax_rate / 100.0) * taxable_amt
        line_total = taxable_amt + tax_amt

        item_details.append({
            "name": name,
            "category": category.upper(),
            "price": price,
            "qty": qty,
            "subtotal": subtotal,
            "item_discount": item_discount,
            "tax_rate": tax_rate,
            "tax_amt": tax_amt,
            "line_total": line_total
        })

    # Cart level threshold discount
    cart_discount_rate = 0.0
    if cart_base_total > 10000.0:
        cart_discount_rate = 0.15
    elif cart_base_total > 5000.0:
        cart_discount_rate = 0.10

    cart_discount = cart_discount_rate * (cart_base_total - total_item_discounts)
    preliminary_total_discount = total_item_discounts + cart_discount

    # Apply Maximum Concession Limit (Rs. 1500 Cap)
    MAX_CONCESSION_LIMIT = 1500.0
    capped_discount_applied = False
    final_discount = preliminary_total_discount

    if preliminary_total_discount > MAX_CONCESSION_LIMIT:
        final_discount = MAX_CONCESSION_LIMIT
        capped_discount_applied = True

    total_tax = sum(item["tax_amt"] for item in item_details)
    grand_total = cart_base_total - final_discount + total_tax

    return {
        "items": item_details,
        "cart_base": cart_base_total,
        "item_discounts": total_item_discounts,
        "cart_discount": cart_discount,
        "prelim_discount": preliminary_total_discount,
        "final_discount": final_discount,
        "capped": capped_discount_applied,
        "total_tax": total_tax,
        "grand_total": grand_total
    }


def main():
    print("=" * 80)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 02: RETAIL BILLING WITH MULTIPLE DISCOUNT RULES")
    print("=" * 80)

    print("\n[INFO] Press Enter on prompt to load realistic demonstration retail basket.\n")
    choice = input("Do you want to use default sample items? (y/n): ").strip().lower()

    if choice != 'n':
        # Name, Category (G/E/C), Price, Qty
        items = [
            ("Basmati Rice 10kg", "G", 1200.0, 2),   # Subtotal: 2400 (>2000, 5% disc)
            ("Bluetooth Headphones", "E", 2800.0, 1), # Subtotal: 2800 (>2000, 5% disc)
            ("Formal Shirt", "C", 1400.0, 2),        # Subtotal: 2800 (>2000, 5% disc)
            ("Cooking Olive Oil", "G", 850.0, 2),    # Subtotal: 1700 (No item disc)
            ("Smart Fitness Band", "E", 1950.0, 1)   # Subtotal: 1950 (No item disc)
        ]
    else:
        n = int(input("Enter number of products in basket: "))
        items = []
        for i in range(n):
            print(f"\n--- Item {i+1} ---")
            p_name = input("Product Name: ").strip()
            p_cat = input("Category (G for Grocery, E for Electronics, C for Clothing): ").strip()
            p_price = float(input("Unit Price (Rs): "))
            p_qty = int(input("Quantity: "))
            items.append((p_name, p_cat, p_price, p_qty))

    invoice = calculate_retail_bill(items)

    print("\n" + "=" * 80)
    print(f"{'RETAIL TAX INVOICE & CONCESSION AUDIT':^80}")
    print("=" * 80)
    print(f"{'Item Name':<22} | {'Cat':<4} | {'Price':<8} | {'Qty':<4} | {'Subtotal':<9} | {'Disc':<7} | {'Tax':<7} | {'Total':<9}")
    print("-" * 80)

    for itm in invoice["items"]:
        print(f"{itm['name']:<22} | {itm['category']:<4} | {itm['price']:<8.2f} | {itm['qty']:<4} | {itm['subtotal']:<9.2f} | {itm['item_discount']:<7.2f} | {itm['tax_amt']:<7.2f} | {itm['line_total']:<9.2f}")

    print("-" * 80)
    print(f"{'Cart Base Gross Amount':<55} : Rs. {invoice['cart_base']:10.2f}")
    print(f"{'Item-Level Threshold Discounts (5% for >2000)':<55} : Rs. {invoice['item_discounts']:10.2f}")
    print(f"{'Cart-Level Discount':<55} : Rs. {invoice['cart_discount']:10.2f}")
    print(f"{'Total Computed Discount':<55} : Rs. {invoice['prelim_discount']:10.2f}")

    if invoice["capped"]:
        print(f"{'** POLICY RULE APPLIED: Maximum Concession Cap Rs.1500.00 **':<55}")
    print(f"{'Net Discount Allowed':<55} : Rs. {invoice['final_discount']:10.2f}")
    print(f"{'Total Taxes (Category Specific: 5%/12%/18%)':<55} : Rs. {invoice['total_tax']:10.2f}")
    print("=" * 80)
    print(f"{'FINAL INVOICE GRAND TOTAL PAYABLE':<55} : Rs. {invoice['grand_total']:10.2f}")
    print("=" * 80)


if __name__ == "__main__":
    main()
