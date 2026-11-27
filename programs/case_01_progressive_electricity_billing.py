"""
Case Study 01: Progressive Electricity Billing
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def calculate_single_bill(units):
    """
    Calculates electricity bill based on progressive consumption slabs.
    Slabs:
      0 - 100 units   : Rs. 2.50 / unit
      101 - 200 units : Rs. 3.75 / unit
      201 - 400 units : Rs. 5.20 / unit
      Above 400 units : Rs. 6.80 / unit
    Fixed Charge: Rs. 75.00
    Surcharge: 5% on energy charges if units > 300
    Rebate: 2% on total bill if units <= 150
    """
    fixed_charge = 75.00
    energy_charge = 0.0

    if units <= 100:
        energy_charge = units * 2.50
    elif units <= 200:
        energy_charge = (100 * 2.50) + ((units - 100) * 3.75)
    elif units <= 400:
        energy_charge = (100 * 2.50) + (100 * 3.75) + ((units - 200) * 5.20)
    else:
        energy_charge = (100 * 2.50) + (100 * 3.75) + (200 * 5.20) + ((units - 400) * 6.80)

    # Calculate surcharge
    surcharge = 0.0
    if units > 300:
        surcharge = 0.05 * energy_charge

    gross_total = energy_charge + fixed_charge + surcharge

    # Calculate rebate
    rebate = 0.0
    if units <= 150:
        rebate = 0.02 * gross_total

    net_payable = gross_total - rebate

    return {
        "units": units,
        "energy_charge": energy_charge,
        "fixed_charge": fixed_charge,
        "surcharge": surcharge,
        "rebate": rebate,
        "net_payable": net_payable
    }


def main():
    print("=" * 70)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 01: PROGRESSIVE ELECTRICITY BILLING SYSTEM")
    print("=" * 70)

    # Sample test data or user input
    months = ["January", "February", "March", "April", "May", "June"]
    monthly_data = []

    print("\n[INFO] Enter monthly electricity consumption (Units in kWh).")
    print("[INFO] Press Enter on prompt to load realistic demonstration data.\n")

    use_demo = input("Do you want to use default academic sample data? (y/n): ").strip().lower()

    if use_demo != 'n':
        sample_units = [95, 140, 230, 310, 420, 560]
        for i in range(len(sample_units)):
            m_name = months[i]
            u = sample_units[i]
            bill = calculate_single_bill(u)
            monthly_data.append((m_name, bill))
    else:
        num_months = int(input("Enter number of months to evaluate (1 to 6): "))
        for i in range(num_months):
            m_name = input(f"Enter Month {i+1} Name: ").strip()
            u = float(input(f"Enter units consumed in {m_name}: "))
            bill = calculate_single_bill(u)
            monthly_data.append((m_name, bill))

    # Tabular Display
    print("\n" + "-" * 75)
    print(f"{'Month':<10} | {'Units':<7} | {'Energy (Rs)':<12} | {'Fixed (Rs)':<10} | {'Surcharge':<10} | {'Net Bill (Rs)':<12}")
    print("-" * 75)

    for m_name, b in monthly_data:
        print(f"{m_name:<10} | {b['units']:<7.1f} | {b['energy_charge']:<12.2f} | {b['fixed_charge']:<10.2f} | {b['surcharge']:<10.2f} | {b['net_payable']:<12.2f}")

    print("-" * 75)

    # Monthly Trend & Anomaly Detection Analysis
    print("\n" + "=" * 70)
    print("                MULTI-MONTH CONSUMPTION & ANOMALY ANALYSIS")
    print("=" * 70)

    total_bill_all_months = 0.0
    total_units_all_months = 0.0

    for i in range(len(monthly_data)):
        m_name, b = monthly_data[i]
        total_bill_all_months += b["net_payable"]
        total_units_all_months += b["units"]

        if i > 0:
            prev_month, prev_b = monthly_data[i-1]
            diff_units = b["units"] - prev_b["units"]
            pct_change = (diff_units / prev_b["units"]) * 100 if prev_b["units"] > 0 else 0

            status_flag = "NORMAL"
            if pct_change >= 25.0:
                status_flag = "!! HIGH INCREASE ANOMALY (>25%) !!"
            elif pct_change <= -25.0:
                status_flag = "SIGNIFICANT REDUCTION (< -25%)"

            print(f"[{m_name} vs {prev_month}]: Units Change: {diff_units:+.1f} kWh ({pct_change:+.2f}%) -> {status_flag}")

    avg_monthly_bill = total_bill_all_months / len(monthly_data)
    avg_monthly_units = total_units_all_months / len(monthly_data)

    print("\n" + "-" * 45)
    print(f"Total Cumulative Bill  : Rs. {total_bill_all_months:.2f}")
    print(f"Average Monthly Units  : {avg_monthly_units:.2f} kWh")
    print(f"Average Monthly Bill   : Rs. {avg_monthly_bill:.2f}")
    print("-" * 45)
    print("=" * 70)
    print("                END OF CASE STUDY 01 REPORT")
    print("=" * 70)


if __name__ == "__main__":
    main()
