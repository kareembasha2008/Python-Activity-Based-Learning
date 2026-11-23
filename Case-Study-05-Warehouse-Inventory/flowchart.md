# Case Study 05: Warehouse Inventory Reconciliation - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input Product Inventory Records/]
    B --> C[Compute Expected = Opening + Incoming - Dispatched]
    C --> D[Compute Discrepancy = Physical - Expected]
    D --> E{Discrepancy < 0?}
    E -- Yes --> F[Status = SHRINKAGE / LOSS]
    E -- No --> G{Discrepancy > 0?}
    G -- Yes --> H[Status = SURPLUS / UNLOGGED]
    G -- No --> I[Status = BALANCED]
    F --> J{Physical <= ReorderLevel?}
    H --> J
    I --> J
    J -- Yes --> K[Replenishment = MaxCapacity - Physical]
    J -- No --> L[Replenishment = 0 Adequate]
    K --> M[Accumulate Totals]
    L --> M
    M --> N{More Products?}
    N -- Yes --> B
    N -- No --> O[/Output Reconciliation Audit Report/]
    O --> P([End])
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
