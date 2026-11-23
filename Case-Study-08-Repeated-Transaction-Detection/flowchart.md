# Case Study 08: Repeated Transaction Detection - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input Transaction Stream Tuples: ID, Acc, Amt, Time, Loc/]
    B --> C[Loop through each transaction Txn_i]
    C --> D{Amt >= 50,000 High Value?}
    D -- Yes --> E[Flag: High-Value Anomaly, Severity = HIGH]
    D -- No --> F[Check Duplicate Replay with other Txn_j]
    E --> F
    F --> G{Same Acc & Same Amt & TimeDiff <= 5 min?}
    G -- Yes --> H[Flag: Potential Duplicate Replay, Severity = HIGH]
    G -- No --> I[Count Txns on Same Account within 10 min window]
    H --> I
    I --> J{Count > 3 Txns in 10 min?}
    J -- Yes --> K[Flag: Velocity Burst Anomaly, Severity = CRITICAL]
    J -- No --> L{Any Flags Set?}
    K --> L
    L -- Yes --> M[Append to Suspicious Audit Records]
    L -- No --> N[Mark Transaction as Normal]
    M --> O{More Transactions?}
    N --> O
    O -- Yes --> C
    O -- No --> P[/Output Suspicious Transaction Audit Statement/]
    P --> Q([End])
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
