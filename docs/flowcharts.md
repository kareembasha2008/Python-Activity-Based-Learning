# Program Flowcharts

This document provides visual flowcharts for all 10 case studies in the **Python Activity-Based Learning** project using GitHub-compatible Mermaid diagrams.

---

## Case Study 1: Progressive Electricity Billing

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

---

## Case Study 2: Retail Billing with Multiple Discount Rules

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

---

## Case Study 3: Attendance Recovery Computation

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

---

## Case Study 4: ATM Transaction Sequence Simulation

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

---

## Case Study 5: Warehouse Inventory Reconciliation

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

---

## Case Study 6: Student Performance Trend Analysis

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

---

## Case Study 7: Student Timetable Conflict Detection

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

---

## Case Study 8: Repeated Transaction Detection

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

---

## Case Study 9: Student Marks Matrix Analysis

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

---

## Case Study 10: Tuple-Based Product Catalogue Audit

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

---
