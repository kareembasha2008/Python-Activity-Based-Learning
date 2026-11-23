# Case Study 01: Progressive Electricity Billing - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input Monthly Units/]
    B --> C{Units <= 100?}
    C -- Yes --> D[Energy = Units * 2.50]
    C -- No --> E{Units <= 200?}
    E -- Yes --> F[Energy = 250 + Units-100 * 3.75]
    E -- No --> G{Units <= 400?}
    G -- Yes --> H[Energy = 250 + 375 + Units-200 * 5.20]
    G -- No --> I[Energy = 250 + 375 + 1040 + Units-400 * 6.80]
    D --> J[Gross = Energy + Fixed 75]
    F --> J
    H --> J
    I --> K{Units > 300?}
    K -- Yes --> L[Surcharge = 5% of Energy]
    K -- No --> M[Surcharge = 0]
    L --> J
    M --> J
    J --> N{Units <= 150?}
    N -- Yes --> O[Rebate = 2% of Gross]
    N -- No --> P[Rebate = 0]
    O --> Q[Net = Gross - Rebate]
    P --> Q
    Q --> R{Month-over-Month Increase >= 25%?}
    R -- Yes --> S[/Flag Anomaly Alert/]
    R -- No --> T[/Display Normal Monthly Bill/]
    S --> U([End])
    T --> U
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
