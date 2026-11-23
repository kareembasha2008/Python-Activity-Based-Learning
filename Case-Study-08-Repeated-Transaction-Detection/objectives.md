# Case Study 08: Repeated Transaction Detection - Objectives

## Program Objectives

- Store and process transaction sequences as tuples: (TxnID, AccountNumber, Amount, TimestampMinutes, Location).
- Detect duplicate replay transactions sharing identical account and amount within a 5-minute threshold.
- Flag regulatory high-value threshold violations (>= Rs. 50,000).
- Detect rapid frequency bursts (> 3 transactions within 10 minutes on the same account).
