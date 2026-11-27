"""
Case Study 05: Warehouse Inventory Reconciliation
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def reconcile_inventory(inventory_records):
    """
    Performs stock reconciliation and replenishment analysis:
    - Expected Closing Stock = Opening + Incoming - Dispatched
    - Discrepancy = Physical Stock - Expected Stock
    - Discrepancy Analysis:
        Discrepancy < 0 -> Shrinkage / Unrecorded dispatch / Spoilage
        Discrepancy > 0 -> Surplus / Counting error
        Discrepancy == 0 -> Balanced
    - Replenishment:
        If Physical Stock <= Reorder Buffer Level:
          Units to Reorder = Target Max Capacity - Physical Stock
    """
    reconciliation_results = []
    total_shrinkage_units = 0
    total_surplus_units = 0
    total_reorder_units = 0

    for record in inventory_records:
        code, name, opening, incoming, dispatched, physical, reorder_level, max_capacity = record

        expected_closing = opening + incoming - dispatched
        discrepancy = physical - expected_closing

        status = "BALANCED"
        if discrepancy < 0:
            status = "SHRINKAGE / LOSS"
            total_shrinkage_units += abs(discrepancy)
        elif discrepancy > 0:
            status = "SURPLUS / UNLOGGED"
            total_surplus_units += discrepancy

        reorder_needed = 0
        reorder_flag = "ADEQUATE"
        if physical <= reorder_level:
            reorder_needed = max_capacity - physical
            reorder_flag = f"REORDER ({reorder_needed} units)"
            total_reorder_units += reorder_needed

        reconciliation_results.append({
            "code": code,
            "name": name,
            "opening": opening,
            "incoming": incoming,
            "dispatched": dispatched,
            "expected": expected_closing,
            "physical": physical,
            "discrepancy": discrepancy,
            "status": status,
            "reorder_level": reorder_level,
            "reorder_needed": reorder_needed,
            "reorder_flag": reorder_flag
        })

    return {
        "items": reconciliation_results,
        "total_shrinkage": total_shrinkage_units,
        "total_surplus": total_surplus_units,
        "total_reorder": total_reorder_units
    }


def main():
    print("=" * 85)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 05: WAREHOUSE INVENTORY RECONCILIATION SYSTEM")
    print("=" * 85)

    print("\n[INFO] Press Enter on prompt to load warehouse demonstration master ledger.\n")
    choice = input("Do you want to use default demonstration warehouse stock? (y/n): ").strip().lower()

    if choice != 'n':
        # Code, Name, Opening, Incoming, Dispatched, Physical, ReorderLevel, MaxCapacity
        inventory_records = [
            ("SKU-101", "Industrial Ball Bearings", 500, 200, 350, 340, 200, 600), # Exp: 350, Phys: 340 -> Shrinkage -10
            ("SKU-102", "Stainless Steel Screws", 1200, 500, 800, 900, 500, 1500), # Exp: 900, Phys: 900 -> Balanced
            ("SKU-103", "Hydraulic Seals", 300, 150, 250, 185, 200, 400),          # Exp: 200, Phys: 185 -> Shrinkage -15, Below Reorder (Req 215)
            ("SKU-104", "Heavy Duty Drive Belts", 150, 80, 110, 130, 80, 250),     # Exp: 120, Phys: 130 -> Surplus +10
            ("SKU-105", "Lubricant Drums (20L)", 80, 40, 70, 45, 50, 120),         # Exp: 50, Phys: 45 -> Shrinkage -5, Below Reorder (Req 75)
            ("SKU-106", "High-Torque Electric Motors", 40, 20, 35, 25, 30, 60)      # Exp: 25, Phys: 25 -> Balanced, Below Reorder (Req 35)
        ]
    else:
        n = int(input("Enter number of warehouse inventory products: "))
        inventory_records = []
        for i in range(n):
            print(f"\n--- Product {i+1} ---")
            code = input("SKU / Product Code: ").strip()
            name = input("Product Description: ").strip()
            op = int(input("Opening Stock: "))
            inc = int(input("Incoming / Received Stock: "))
            disp = int(input("Dispatched / Sold Stock: "))
            phys = int(input("Physical Counted Stock: "))
            rl = int(input("Reorder Threshold Buffer: "))
            mc = int(input("Target Maximum Capacity: "))
            inventory_records.append((code, name, op, inc, disp, phys, rl, mc))

    report = reconcile_inventory(inventory_records)

    print("\n" + "=" * 90)
    print(f"{'WAREHOUSE RECONCILIATION AUDIT & DISCREPANCY STATEMENT':^90}")
    print("=" * 90)
    print(f"{'SKU':<8} | {'Description':<24} | {'Open':<5} | {'In':<4} | {'Out':<4} | {'Exp':<5} | {'Phys':<5} | {'Diff':<5} | {'Replenishment'}")
    print("-" * 90)

    for item in report["items"]:
        diff_str = f"{item['discrepancy']:+d}"
        print(f"{item['code']:<8} | {item['name']:<24} | {item['opening']:<5} | {item['incoming']:<4} | {item['dispatched']:<4} | {item['expected']:<5} | {item['physical']:<5} | {diff_str:<5} | {item['reorder_flag']}")

    print("-" * 90)
    print(f"{'Total Net Stock Shrinkage / Missing Units':<45} : {report['total_shrinkage']} units")
    print(f"{'Total Unlogged Surplus Units':<45} : {report['total_surplus']} units")
    print(f"{'Total Urgent Purchase Replenishment Demand':<45} : {report['total_reorder']} units")
    print("=" * 90)
    print("                      END OF CASE STUDY 05 REPORT")
    print("=" * 90)


if __name__ == "__main__":
    main()
