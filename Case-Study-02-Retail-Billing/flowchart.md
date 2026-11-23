# Case Study 02: Retail Billing with Multiple Discount Rules - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input Product Items: Name, Cat, Price, Qty/]
    B --> C[Compute Item Subtotal = Price * Qty]
    C --> D{Subtotal > 2000?}
    D -- Yes --> E[Item Disc = 5% of Subtotal]
    D -- No --> F[Item Disc = 0]
    E --> G[Determine Tax Rate based on Category: G=5%, C=12%, E=18%]
    F --> G
    G --> H[Compute Line Tax & Accumulate Cart Base]
    H --> I{Cart Base > 10000?}
    I -- Yes --> J[Cart Disc = 15%]
    I -- No --> K{Cart Base > 5000?}
    K -- Yes --> L[Cart Disc = 10%]
    K -- No --> M[Cart Disc = 0]
    J --> N[Prelim Disc = Item Disc + Cart Disc]
    L --> N
    M --> N
    N --> O{Prelim Disc > 1500?}
    O -- Yes --> P[Capped Discount = 1500.00]
    O -- No --> Q[Final Disc = Prelim Disc]
    P --> R[Grand Total = Cart Base - Final Disc + Total Tax]
    Q --> R
    R --> S[/Print Itemized Formatted Invoice/]
    S --> T([End])
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
