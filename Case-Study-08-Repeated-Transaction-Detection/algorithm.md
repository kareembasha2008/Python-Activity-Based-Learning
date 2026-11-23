# Case Study 08: Repeated Transaction Detection - Algorithm

## Step-by-Step Algorithm

1. Start and input transaction stream tuples: (TxnID, Account, Amount, TimeMinutes, Location).
2. Initialize an empty flagged list.
3. For each transaction txn_i:
4.   Initialize flagged = False, reasons = [], severity = 'NORMAL'.
5.   If Amount_i >= 50000: Set flagged = True, append 'High-Value Transaction', severity = 'HIGH'.
6.   Compare with every other transaction txn_j (j != i):
7.     If Account_i == Account_j and Amount_i == Amount_j and abs(Time_i - Time_j) <= 5:
8.       Set flagged = True, append duplicate warning, severity = 'HIGH'.
9.   Count transactions on Account_i occurring within (Time_i - 10) to Time_i:
10.     If count > 3: Set flagged = True, append 'Velocity Anomaly', severity = 'CRITICAL'.
11.   If flagged is True, append txn_i to flagged audit list.
12. Display ledger table, flagged risk anomalies, and end.
