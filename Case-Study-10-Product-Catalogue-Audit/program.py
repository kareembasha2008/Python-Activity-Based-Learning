"""
Case Study 10: Tuple-Based Product Catalogue Audit
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def validate_and_audit_catalogue(catalogue_tuples):
    """
    Processes product records stored as immutable tuples:
      (ProductID, Name, Category, UnitPrice, StockQty, ReorderLevel)
    
    Validations:
    1. Product ID format: Must be string starting with 'PRD' and length >= 6.
    2. Price validation: Must be a positive numeric value (> 0).
    3. Quantity validation: StockQty and ReorderLevel must be non-negative integers (>= 0).
    4. Category validation: Must be one of recognized categories.
    
    Audits:
    1. Total inventory value of all valid products: Sum(UnitPrice * StockQty).
    2. Category-wise inventory valuation.
    3. Replenishment alert: Flag products where StockQty <= ReorderLevel.
    """
    VALID_CATEGORIES = ["HARDWARE", "ELECTRONICS", "STATIONERY", "FURNITURE"]
    
    valid_records = []
    invalid_records = []
    reorder_records = []
    total_valuation = 0.0
    category_valuation = {}

    for item in catalogue_tuples:
        # Tuple unpacking
        pid, name, category, price, stock, reorder = item
        errors = []

        # Rule 1: Product ID Format
        if not isinstance(pid, str) or not pid.upper().startswith("PRD") or len(pid) < 6:
            errors.append("Malformed Product ID (must start with 'PRD' & length >= 6)")

        # Rule 2: Price Validation
        if not (isinstance(price, (int, float)) and price > 0):
            errors.append("Invalid Unit Price (must be > 0)")

        # Rule 3: Stock and Reorder Non-negative
        if not (isinstance(stock, int) and stock >= 0):
            errors.append("Invalid Stock Quantity (must be integer >= 0)")
        if not (isinstance(reorder, int) and reorder >= 0):
            errors.append("Invalid Reorder Level (must be integer >= 0)")

        # Rule 4: Category check
        cat_clean = category.upper().strip() if isinstance(category, str) else ""
        if cat_clean not in VALID_CATEGORIES:
            errors.append(f"Unrecognized Category '{category}' (Allowed: {', '.join(VALID_CATEGORIES)})")

        if errors:
            invalid_records.append({
                "record": item,
                "reasons": "; ".join(errors)
            })
        else:
            item_val = price * stock
            total_valuation += item_val
            category_valuation[cat_clean] = category_valuation.get(cat_clean, 0.0) + item_val

            is_reorder = (stock <= reorder)
            deficit = (reorder - stock) if is_reorder else 0

            audit_item = {
                "pid": pid,
                "name": name,
                "category": cat_clean,
                "price": price,
                "stock": stock,
                "reorder": reorder,
                "item_value": item_val,
                "needs_reorder": is_reorder,
                "deficit": deficit
            }
            valid_records.append(audit_item)

            if is_reorder:
                reorder_records.append(audit_item)

    return {
        "valid_records": valid_records,
        "invalid_records": invalid_records,
        "reorder_records": reorder_records,
        "total_valuation": total_valuation,
        "category_valuation": category_valuation
    }


def main():
    print("=" * 85)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 10: TUPLE-BASED PRODUCT CATALOGUE AUDIT SYSTEM")
    print("=" * 85)

    print("\n[INFO] Press Enter on prompt to load enterprise catalogue tuple database.\n")
    choice = input("Do you want to use default demonstration catalogue tuples? (y/n): ").strip().lower()

    if choice != 'n':
        # (ProductID, Name, Category, UnitPrice, StockQty, ReorderLevel)
        catalogue_tuples = [
            ("PRD-101", "Ergonomic Office Chair", "FURNITURE", 4500.0, 15, 20),   # Reorder alert (Stock 15 <= 20)
            ("PRD-102", "Wireless Optical Mouse", "ELECTRONICS", 650.0, 80, 25),  # Normal
            ("PRD-103", "Mechanical Keyboard", "ELECTRONICS", 2200.0, 8, 15),     # Reorder alert (Stock 8 <= 15)
            ("PRD-104", "Hardcover Notebooks (Pack of 5)", "STATIONERY", 350.0, 120, 30), # Normal
            ("PRD-105", "Steel Storage Cabinet", "FURNITURE", 8500.0, 4, 5),      # Reorder alert (Stock 4 <= 5)
            ("PRD-106", "High-Speed HDMI Cable", "ELECTRONICS", 450.0, 50, 15),   # Normal
            # Deliberate invalid records to demonstrate audit validation:
            ("INVALID-99", "Damaged Desk Lamp", "FURNITURE", 850.0, 10, 5),       # Invalid ID prefix
            ("PRD-108", "Defective Monitor", "ELECTRONICS", -1200.0, 5, 2),        # Negative price
            ("PRD-109", "Mysterious Component", "COSMETICS", 400.0, 10, 5)        # Unrecognized category
        ]
    else:
        n = int(input("Enter number of product catalogue items: "))
        catalogue_tuples = []
        for i in range(n):
            print(f"\n--- Product Tuple {i+1} ---")
            pid = input("Product ID (e.g. PRD-101): ").strip()
            name = input("Product Description: ").strip()
            cat = input("Category (HARDWARE/ELECTRONICS/STATIONERY/FURNITURE): ").strip().upper()
            price = float(input("Unit Price (Rs): "))
            stock = int(input("Current Stock Qty: "))
            reorder = int(input("Reorder Threshold Qty: "))
            catalogue_tuples.append((pid, name, cat, price, stock, reorder))

    report = validate_and_audit_catalogue(catalogue_tuples)

    print("\n" + "=" * 90)
    print(f"{'VERIFIED PRODUCT CATALOGUE & INVENTORY AUDIT':^90}")
    print("=" * 90)
    print(f"{'PID':<9} | {'Description':<28} | {'Category':<12} | {'Price':<8} | {'Stock':<6} | {'Reorder':<7} | {'Total Value'}")
    print("-" * 90)

    for item in report["valid_records"]:
        reorder_mark = " *REORDER*" if item["needs_reorder"] else ""
        print(f"{item['pid']:<9} | {item['name']:<28} | {item['category']:<12} | {item['price']:<8.2f} | {item['stock']:<6} | {item['reorder']:<7} | Rs.{item['item_value']:9.2f}{reorder_mark}")

    print("-" * 90)
    print(f"{'TOTAL CUMULATIVE INVENTORY VALUATION':<65} : Rs. {report['total_valuation']:12.2f}")
    print("-" * 90)

    print("\nCATEGORY-WISE ASSET VALUATION BREAKDOWN:")
    for cat, val in report["category_valuation"].items():
        pct = (val / report["total_valuation"]) * 100.0 if report["total_valuation"] > 0 else 0
        print(f"  • {cat:<15} : Rs. {val:10.2f} ({pct:5.1f}%)")

    print("\n" + "=" * 90)
    print(f"{'STOCK REPLENISHMENT ACTION REQUIRED (' + str(len(report['reorder_records'])) + ' ITEMS)':^90}")
    print("=" * 90)
    for r in report["reorder_records"]:
        print(f"  [ACTION] {r['pid']} - {r['name']}: Stock ({r['stock']}) <= Threshold ({r['reorder']}) | Immediate Deficit: {r['deficit']} units")

    if report["invalid_records"]:
        print("\n" + "=" * 90)
        print(f"{'AUDIT REJECTIONS & MALFORMED TUPLES DETECTED (' + str(len(report['invalid_records'])) + ' ENTRIES)':^90}")
        print("=" * 90)
        for inv in report["invalid_records"]:
            print(f"  [REJECTED TUPLE] {inv['record']}")
            print(f"  Reason(s): {inv['reasons']}\n")

    print("=" * 90)
    print("                      END OF CASE STUDY 10 REPORT")
    print("=" * 90)


if __name__ == "__main__":
    main()
