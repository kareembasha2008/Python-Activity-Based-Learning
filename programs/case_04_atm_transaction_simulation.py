"""
Case Study 04: ATM Transaction Sequence Simulation
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def simulate_atm_transactions(initial_balance, transactions):
    """
    Processes a list of transactions with banking constraints:
    - Minimum Balance: Rs. 1000.00
    - Daily Withdrawal Limit: Rs. 25000.00
    - Single Transaction Withdrawal Limit: Rs. 10000.00
    - Currency Denomination: Must be a multiple of Rs. 100
    """
    MIN_BALANCE = 1000.0
    DAILY_WITHDRAWAL_LIMIT = 25000.0
    SINGLE_WITHDRAWAL_LIMIT = 10000.0

    current_balance = float(initial_balance)
    total_withdrawn_today = 0.0
    audit_trail = []

    for txn in transactions:
        txn_id, txn_type, amount = txn
        txn_type_clean = txn_type.upper().strip()
        status = "REJECTED"
        reason = ""

        if amount <= 0:
            reason = "Invalid amount (must be positive)"
        elif txn_type_clean == "DEPOSIT":
            current_balance += amount
            status = "SUCCESS"
            reason = "Cash deposited successfully"
        elif txn_type_clean == "WITHDRAWAL":
            if amount % 100 != 0:
                reason = "Invalid denomination (must be multiple of Rs. 100)"
            elif amount > SINGLE_WITHDRAWAL_LIMIT:
                reason = f"Exceeds single txn limit (Max Rs. {SINGLE_WITHDRAWAL_LIMIT:.0f})"
            elif (total_withdrawn_today + amount) > DAILY_WITHDRAWAL_LIMIT:
                remaining_quota = DAILY_WITHDRAWAL_LIMIT - total_withdrawn_today
                reason = f"Exceeds daily limit (Remaining quota: Rs. {remaining_quota:.0f})"
            elif (current_balance - amount) < MIN_BALANCE:
                reason = f"Violates minimum balance rule (Min required: Rs. {MIN_BALANCE:.0f})"
            else:
                current_balance -= amount
                total_withdrawn_today += amount
                status = "SUCCESS"
                reason = "Dispensed cash successfully"
        else:
            reason = "Unsupported transaction type"

        audit_trail.append({
            "txn_id": txn_id,
            "type": txn_type_clean,
            "amount": amount,
            "status": status,
            "balance": current_balance,
            "reason": reason
        })

    return {
        "initial_balance": initial_balance,
        "final_balance": current_balance,
        "total_withdrawn": total_withdrawn_today,
        "audit_trail": audit_trail
    }


def main():
    print("=" * 80)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 04: ATM TRANSACTION SEQUENCE SIMULATOR")
    print("=" * 80)

    print("\n[INFO] Press Enter on prompt to load realistic demonstration banking sequence.\n")
    choice = input("Do you want to use default demonstration transaction stream? (y/n): ").strip().lower()

    if choice != 'n':
        opening_balance = 20000.0
        # (TxnID, Type, Amount)
        transactions = [
            ("TXN-101", "DEPOSIT", 5000.0),       # Successful deposit -> 25000
            ("TXN-102", "WITHDRAWAL", 8000.0),    # Successful withdrawal -> 17000
            ("TXN-103", "WITHDRAWAL", 12000.0),   # REJECT: Exceeds single limit 10k
            ("TXN-104", "WITHDRAWAL", 450.0),     # REJECT: Not multiple of 100
            ("TXN-105", "WITHDRAWAL", 10000.0),   # Successful withdrawal -> 7000 (Withdrawn: 18k)
            ("TXN-106", "WITHDRAWAL", 8000.0),    # REJECT: Daily limit exceeded (18k+8k = 26k > 25k)
            ("TXN-107", "WITHDRAWAL", 6500.0),    # REJECT: Minimum balance violation (7000 - 6500 = 500 < 1000)
            ("TXN-108", "WITHDRAWAL", 5000.0),    # Successful withdrawal -> 2000 (Withdrawn: 23k)
            ("TXN-109", "DEPOSIT", -500.0),       # REJECT: Negative amount
            ("TXN-110", "DEPOSIT", 3000.0)        # Successful deposit -> 5000
        ]
    else:
        opening_balance = float(input("Enter Initial Account Balance (Rs): "))
        n = int(input("Enter number of transactions to process: "))
        transactions = []
        for i in range(n):
            tid = f"TXN-{101+i}"
            ttype = input(f"Transaction {i+1} Type (DEPOSIT / WITHDRAWAL): ").strip().upper()
            tamt = float(input(f"Transaction {i+1} Amount (Rs): "))
            transactions.append((tid, ttype, tamt))

    result = simulate_atm_transactions(opening_balance, transactions)

    print("\n" + "=" * 80)
    print(f"{'ATM PASSBOOK & DETAILED AUDIT TRAIL':^80}")
    print("=" * 80)
    print(f"Opening Balance : Rs. {result['initial_balance']:.2f}")
    print("-" * 80)
    print(f"{'Txn ID':<8} | {'Type':<10} | {'Amount':<9} | {'Status':<9} | {'Balance':<10} | {'Remarks / Reason'}")
    print("-" * 80)

    for log in result["audit_trail"]:
        print(f"{log['txn_id']:<8} | {log['type']:<10} | {log['amount']:<9.2f} | {log['status']:<9} | {log['balance']:<10.2f} | {log['reason']}")

    print("-" * 80)
    print(f"{'Total Amount Withdrawn Today':<45} : Rs. {result['total_withdrawn']:10.2f} / Rs. 25000.00")
    print(f"{'Final Closing Account Balance':<45} : Rs. {result['final_balance']:10.2f}")
    print("=" * 80)
    print("                      END OF CASE STUDY 04 REPORT")
    print("=" * 80)


if __name__ == "__main__":
    main()
