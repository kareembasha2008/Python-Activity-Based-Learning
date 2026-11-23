# Case Study 04: ATM Transaction Sequence Simulation - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Initialize Balance & Limits: MinBal=1000, DailyLimit=25000/]
    B --> C[/Get Next Transaction: ID, Type, Amount/]
    C --> D{Amount <= 0?}
    D -- Yes --> E[Reject: Invalid Amount]
    D -- No --> F{Type == DEPOSIT?}
    F -- Yes --> G[Balance = Balance + Amount -> Log Success]
    F -- No --> H{Amount % 100 == 0?}
    H -- No --> I[Reject: Invalid Denomination]
    H -- Yes --> J{Amount <= 10000 Single Limit?}
    J -- No --> K[Reject: Exceeds Single Limit]
    J -- Yes --> L{DailyWithdrawn + Amount <= 25000?}
    L -- No --> M[Reject: Exceeds Daily Limit]
    L -- Yes --> N{Balance - Amount >= 1000 MinBal?}
    N -- No --> O[Reject: Violates Min Balance]
    N -- Yes --> P[Balance = Balance - Amount, DailyWithdrawn += Amount -> Log Success]
    E --> Q{More Transactions?}
    G --> Q
    I --> Q
    K --> Q
    M --> Q
    O --> Q
    P --> Q
    Q -- Yes --> C
    Q -- No --> R[/Display Passbook Audit Trail & Final Balance/]
    R --> S([End])
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
