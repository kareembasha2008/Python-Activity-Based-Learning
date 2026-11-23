# Case Study 03: Attendance Recovery Computation - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input: Conducted, Attended, Target %, Scheduled/]
    B --> C{Attended <= Conducted?}
    C -- No --> D[/Error: Invalid Attendance Data/]
    D --> E([End])
    C -- Yes --> F[Compute Current % = Attended/Conducted * 100]
    F --> G{Current % < Target %?}
    G -- Yes --> H[Compute x = ceil Target*Conducted - 100*Attended / 100-Target]
    H --> I{x <= Remaining Classes?}
    I -- Yes --> J[/Status: Feasible - Must attend next x classes/]
    I -- No --> K[/Status: Critical - Deficit exceeds semester capacity/]
    G -- No --> L[Compute Safe Absence m = floor Attended - Target*Conducted / Target]
    L --> M[/Status: Eligible - Can safely miss m classes/]
    J --> N([End])
    K --> N
    M --> N
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
