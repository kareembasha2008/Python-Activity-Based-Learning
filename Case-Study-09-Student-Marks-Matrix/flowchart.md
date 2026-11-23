# Case Study 09: Student Marks Matrix Analysis - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input 2D Marks Matrix: Students x Subjects/]
    B --> C[Row-Wise Loop: Compute Student Total & Percentage]
    C --> D[Assign Letter Grade & Rank Students by Total]
    D --> E[Column-Wise Loop: Extract Column Scores for Subject j]
    E --> F[Compute Subject Average, Max, Min, and Pass %]
    F --> G[Identify Subject Topper Student Names]
    G --> H{Subject Average < 50%?}
    H -- Yes --> I[Flag Subject for Curriculum Review Alert]
    H -- No --> J[Subject Performance Healthy]
    I --> K{More Subjects?}
    J --> K
    K -- Yes --> E
    K -- No --> L[/Output Student Rank Matrix & Subject Statistics/]
    L --> M([End])
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
