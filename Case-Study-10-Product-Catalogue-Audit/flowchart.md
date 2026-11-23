# Case Study 10: Tuple-Based Product Catalogue Audit - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input Product Catalogue Tuples/]
    B --> C[Unpack Tuple: PID, Name, Cat, Price, Stock, Reorder]
    C --> D{Validate: PID format, Price > 0, Stock >= 0, Cat in list?}
    D -- Invalid --> E[Log Tuple in Quarantine Rejection List with Reasons]
    D -- Valid --> F[Compute Item Valuation = Price * Stock]
    F --> G[Accumulate Total Valuation & Category Breakdown]
    G --> H{Stock <= Reorder Level?}
    H -- Yes --> I[Flag Replenishment Alert: Deficit = Reorder - Stock]
    H -- No --> J[Stock Level Adequate]
    I --> K{More Tuples?}
    J --> K
    E --> K
    K -- Yes --> C
    K -- No --> L[/Output Verified Catalogue, Valuations & Alerts/]
    L --> M([End])
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
