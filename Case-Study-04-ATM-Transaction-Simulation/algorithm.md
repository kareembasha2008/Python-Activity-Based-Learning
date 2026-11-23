# Case Study 04: ATM Transaction Sequence Simulation - Algorithm

## Step-by-Step Algorithm

1. Start and initialize current balance with opening balance, and set daily withdrawal total to 0.
2. Input a stream of transaction tuples: (TxnID, Type, Amount).
3. For each transaction in stream:
4.   If Amount <= 0, reject with 'Invalid Amount'.
5.   If Type is DEPOSIT: Add amount to balance, log SUCCESS.
6.   If Type is WITHDRAWAL:
7.     Check if Amount is multiple of 100; if not, reject.
8.     Check if Amount > Single Limit (10000); if so, reject.
9.     Check if daily withdrawn + Amount > Daily Limit (25000); if so, reject.
10.     Check if balance - Amount < Minimum Balance (1000); if so, reject.
11.     If all checks pass: balance = balance - Amount, daily withdrawn += Amount, log SUCCESS.
12. Format and display complete chronological audit passbook, and end.
