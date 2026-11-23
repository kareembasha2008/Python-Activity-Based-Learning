# Case Study 06: Student Performance Trend Analysis - Flowchart Specification

## Mermaid Flowchart Diagram

```mermaid
graph TD
    A([Start]) --> B[/Input Student Records: Name, Exam Score Matrices/]
    B --> C[Compute Overall % for Exam 1, Exam 2, Exam 3]
    C --> D[Compute Subject-Wise Averages across all Exams]
    D --> E{Subject Score < 45% in multiple exams?}
    E -- Yes --> F[Flag Subject as Critical Weakness]
    E -- No --> G[Subject Performance Satisfactory]
    F --> H[Compute Net Improvement = Last Exam % - First Exam %]
    G --> H
    H --> I{Scores Strictly Increasing & Net Diff >= 8%?}
    I -- Yes --> J[Trend = Steadily Improving / Progressive Improver]
    I -- No --> K{Scores Strictly Decreasing?}
    K -- Yes --> L[Trend = Declining / Remediation Needed]
    K -- No --> M[Trend = Consistent or Fluctuating]
    J --> N[/Assign Performance Tier Classification/]
    L --> N
    M --> N
    N --> O[/Output Cohort Summary & Advisory Alerts/]
    O --> P([End])
```

*(See `flowchart.png` in this folder for the rendered high-resolution image representation).*
