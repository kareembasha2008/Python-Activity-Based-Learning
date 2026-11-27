"""
Case Study 08: Repeated Transaction Detection
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def detect_suspicious_transactions(transaction_list):
    """
    Processes transaction stream stored as tuples:
      (TxnID, AccountNumber, Amount, TimestampMinutes, Location/Channel)
    
    Detects:
    1. Duplicate / Replay Transactions:
       Same AccountNumber, Same Amount within <= 5 minutes window.
    2. High-Value Threshold Violation:
       Single transaction exceeding Rs. 50,000.00.
    3. Rapid Frequency Burst:
       More than 3 transactions on the same account within a 10-minute window.
    """
    flagged_records = []
    num_txns = len(transaction_list)

    # Track duplicates and rapid frequency
    for i in range(num_txns):
        tid1, acc1, amt1, t1, loc1 = transaction_list[i]
        is_flagged = False
        reasons = []
        severity = "NORMAL"

        # Check 1: High-Value Threshold
        if amt1 >= 50000.0:
            is_flagged = True
            reasons.append(f"High-Value Transaction (Rs. {amt1:,.2f} >= Rs. 50,000)")
            severity = "HIGH"

        # Check 2: Duplicate Replay
        for j in range(num_txns):
            if i != j:
                tid2, acc2, amt2, t2, loc2 = transaction_list[j]
                if acc1 == acc2 and abs(amt1 - amt2) < 0.01:
                    time_diff = abs(t1 - t2)
                    if 0 <= time_diff <= 5:
                        is_flagged = True
                        reasons.append(f"Potential Duplicate Replay with {tid2} within {time_diff} min(s)")
                        if severity != "CRITICAL":
                            severity = "HIGH"

        # Check 3: Burst Frequency (>3 transactions within 10 minutes)
        burst_count = 1
        for k in range(num_txns):
            if i != k:
                tid3, acc3, amt3, t3, loc3 = transaction_list[k]
                if acc1 == acc3 and 0 <= (t1 - t3) <= 10:
                    burst_count += 1
        
        if burst_count > 3:
            is_flagged = True
            reasons.append(f"Velocity Anomaly: {burst_count} transactions within 10-min window")
            severity = "CRITICAL"

        if is_flagged:
            flagged_records.append({
                "txn_id": tid1,
                "account": acc1,
                "amount": amt1,
                "timestamp": t1,
                "location": loc1,
                "reasons": "; ".join(reasons),
                "severity": severity
            })

    return flagged_records


def main():
    print("=" * 85)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 08: REPEATED & SUSPICIOUS TRANSACTION DETECTION")
    print("=" * 85)

    print("\n[INFO] Press Enter on prompt to load banking core transaction stream.\n")
    choice = input("Do you want to use default demonstration banking logs? (y/n): ").strip().lower()

    if choice != 'n':
        # (TxnID, AccountNumber, Amount, TimestampMinutes, Location/Channel)
        transaction_list = [
            ("TXN-701", "ACC-1004", 4500.0,  12, "Guntur POS"),
            ("TXN-702", "ACC-1004", 4500.0,  14, "Guntur POS"),        # Duplicate of TXN-701 within 2 mins!
            ("TXN-703", "ACC-2099", 75000.0, 25, "Vijayawada Branch"), # High Value Threshold (75k > 50k)
            ("TXN-704", "ACC-3112", 1200.0,  30, "Online Gateway"),
            ("TXN-705", "ACC-5520", 2500.0,  40, "ATM Kiosk 1"),
            ("TXN-706", "ACC-5520", 3000.0,  42, "ATM Kiosk 1"),
            ("TXN-707", "ACC-5520", 2800.0,  45, "ATM Kiosk 2"),
            ("TXN-708", "ACC-5520", 3500.0,  48, "Online App"),        # 4th transaction for ACC-5520 in 8 mins (Burst!)
            ("TXN-709", "ACC-8810", 60000.0, 55, "Mobile Banking"),    # High Value
            ("TXN-710", "ACC-9921", 850.0,   60, "Grocery Merchant")
        ]
    else:
        n = int(input("Enter number of transactions to audit: "))
        transaction_list = []
        for i in range(n):
            print(f"\n--- Transaction {i+1} ---")
            tid = input("Transaction ID: ").strip()
            acc = input("Account Number: ").strip()
            amt = float(input("Amount (Rs): "))
            tmin = int(input("Timestamp (in minutes from start of day): "))
            loc = input("Channel / Location: ").strip()
            transaction_list.append((tid, acc, amt, tmin, loc))

    suspicious_entries = detect_suspicious_transactions(transaction_list)

    print("\n" + "=" * 90)
    print(f"{'TRANSACTION AUDIT LEDGER - TOTAL ENTRIES: ' + str(len(transaction_list)):^90}")
    print("=" * 90)
    print(f"{'Txn ID':<8} | {'Account':<10} | {'Amount (Rs)':<12} | {'Time (min)':<10} | {'Channel / Location'}")
    print("-" * 90)
    for t in transaction_list:
        print(f"{t[0]:<8} | {t[1]:<10} | {t[2]:<12.2f} | {t[3]:<10} | {t[4]}")
    print("-" * 90)

    print("\n" + "=" * 90)
    print(f"{'SUSPICIOUS & FRAUD RISK ANOMALY DETECTIONS':^90}")
    print("=" * 90)
    print(f"Total Suspicious Flags Triggered: {len(suspicious_entries)}")
    print("-" * 90)
    print(f"{'Txn ID':<8} | {'Account':<10} | {'Amount':<10} | {'Severity':<9} | {'Flagged Risk Reason'}")
    print("-" * 90)

    for entry in suspicious_entries:
        print(f"{entry['txn_id']:<8} | {entry['account']:<10} | {entry['amount']:<10.2f} | {entry['severity']:<9} | {entry['reasons']}")

    print("-" * 90)
    print("=" * 90)
    print("                      END OF CASE STUDY 08 REPORT")
    print("=" * 90)


if __name__ == "__main__":
    main()
