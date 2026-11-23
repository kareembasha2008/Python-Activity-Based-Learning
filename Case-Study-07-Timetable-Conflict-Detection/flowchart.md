# Case Study 07: Student Timetable Conflict Detection - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input Timetable Schedule Tuples/]
    B --> C[Loop i from 0 to N-1]
    C --> D[Loop j from i+1 to N]
    D --> E{Same Day: Day_i == Day_j?}
    E -- No --> D
    E -- Yes --> F{Overlap: max Start_i, Start_j < min End_i, End_j?}
    F -- No --> D
    F -- Yes --> G{Same Section: Sec_i == Sec_j?}
    G -- Yes --> H[Log Section Student Clash]
    G -- No --> I{Same Room: Room_i == Room_j?}
    I -- Yes --> J[Log Room Double-Booking Clash]
    I -- No --> K{Same Faculty: Inst_i == Inst_j?}
    K -- Yes --> L[Log Faculty Schedule Clash]
    K -- No --> D
    H --> D
    J --> D
    L --> D
    D --> M{Clashes Found > 0?}
    M -- Yes --> N[/Output Conflict Audit Report with Details/]
    M -- No --> O[/Output Schedule Approved - Zero Conflicts/]
    N --> P([End])
    O --> P
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
