# Program Flowcharts

This document provides visual flowcharts for all 10 case studies in the **Python Activity-Based Learning** project using GitHub-compatible Mermaid diagrams.

---

## Case Study 1: Progressive Electricity Billing

```mermaid
flowchart TD
    Start([Start]) --> Input[/"Input Monthly Units (kWh)"/]
    Input --> Slab1{"Units <= 100?"}
    Slab1 -- Yes --> Rate1["Energy = Units * 2.50"]
    Slab1 -- No --> Slab2{"Units <= 200?"}
    Slab2 -- Yes --> Rate2["Energy = (100 * 2.50) + (Units - 100) * 3.75"]
    Slab2 -- No --> Slab3{"Units <= 400?"}
    Slab3 -- Yes --> Rate3["Energy = (100 * 2.50) + (100 * 3.75) + (Units - 200) * 5.20"]
    Slab3 -- No --> Rate4["Energy = 250 + 375 + 1040 + (Units - 400) * 6.80"]
    
    Rate1 --> Gross["Gross = Energy + Fixed Charge (Rs. 75.00)"]
    Rate2 --> Gross
    Rate3 --> Gross
    Rate4 --> SurchCheck{"Units > 300?"}
    
    SurchCheck -- Yes --> AddSurch["Surcharge = 5% of Energy Charges"]
    SurchCheck -- No --> NoSurch["Surcharge = 0.0"]
    AddSurch --> Gross
    NoSurch --> Gross
    
    Gross --> RebateCheck{"Units <= 150?"}
    RebateCheck -- Yes --> AddRebate["Rebate = 2% of Gross Bill"]
    RebateCheck -- No --> NoRebate["Rebate = 0.0"]
    AddRebate --> Net["Net Payable = Gross - Rebate"]
    NoRebate --> Net
    
    Net --> SurgeCheck{"Month-over-Month Increase >= 25%?"}
    SurgeCheck -- Yes --> Alert[/"Flag: Abnormal Surge Anomaly (>= 25%)"/]
    SurgeCheck -- No --> NormalBill[/"Status: Normal Consumption"/]
    Alert --> Display[/"Display Itemized Bill & Cumulative Metrics"/]
    NormalBill --> Display
    Display --> End([End])
```

---

## Case Study 2: Retail Billing with Multiple Discount Rules

```mermaid
flowchart TD
    Start([Start]) --> Init["Initialize cart list: products (name, category, price, quantity)"]
    Init --> InputItems[/"Input Product Details"/]
    InputItems --> CalcSubtotal["Compute Subtotal = Sum(Price * Quantity)"]
    
    CalcSubtotal --> DiscCheck{"Subtotal > 3,000?"}
    DiscCheck -- Yes --> Tier2{"Subtotal > 5,000?"}
    Tier2 -- Yes --> Disc10["Discount Rate = 10%"]
    Tier2 -- No --> Disc5["Discount Rate = 5%"]
    DiscCheck -- No --> Disc0["Discount Rate = 0%"]
    
    Disc10 --> CalcDisc["Preliminary Discount = Subtotal * Discount Rate"]
    Disc5 --> CalcDisc
    Disc0 --> CalcDisc
    
    CalcDisc --> CapCheck{"Preliminary Discount > 1,000?"}
    CapCheck -- Yes --> ApplyCap["Final Discount = 1,000.00 (Max Concession Cap)"]
    CapCheck -- No --> ApplyNormal["Final Discount = Preliminary Discount"]
    
    ApplyCap --> TaxCalc["Compute Category Taxes: Grocery 5%, Clothing 12%, Electronics 18%"]
    ApplyNormal --> TaxCalc
    
    TaxCalc --> FinalTotal["Final Payable = (Subtotal - Final Discount) + Total Tax"]
    FinalTotal --> OutputInvoice[/"Print Formatted Itemized POS Tax Invoice"/]
    OutputInvoice --> End([End])
```

---

## Case Study 3: Attendance Recovery Computation

```mermaid
flowchart TD
    Start([Start]) --> Input[/"Input: Course, Classes Conducted, Classes Attended, Target (75%), Remaining"/]
    Input --> ValidCheck{"Attended <= Conducted?"}
    ValidCheck -- No --> Error[/"Error: Attended classes cannot exceed conducted classes"/]
    Error --> End([End])
    
    ValidCheck -- Yes --> CalcCurrent["Current Percentage = (Attended / Conducted) * 100"]
    CalcCurrent --> ThresholdCheck{"Current Percentage >= 75.0%?"}
    
    ThresholdCheck -- Yes --> SafeCalc["Compute Safe Absences = floor((Attended - 0.75 * Conducted) / 0.75)"]
    SafeCalc --> EligibleStatus[/"Status: ELIGIBLE - Can safely miss allowed classes"/]
    EligibleStatus --> End
    
    ThresholdCheck -- No --> WhileInit["Initialize Needed Classes = 0"]
    WhileInit --> WhileLoop{"((Attended + Needed) / (Conducted + Needed)) * 100 < 75.0%?"}
    WhileLoop -- Yes --> IncClasses["Needed = Needed + 1"]
    IncClasses --> WhileLoop
    WhileLoop -- No --> FeasibilityCheck{"Needed <= Remaining Classes?"}
    
    FeasibilityCheck -- Yes --> FeasibleStatus[/"Status: RECOVERY FEASIBLE - Must attend consecutive classes"/]
    FeasibilityCheck -- No --> CriticalStatus[/"Status: CONDONATION RISK - Deficit exceeds semester remaining classes"/]
    FeasibleStatus --> End
    CriticalStatus --> End
```

---

## Case Study 4: ATM Transaction Sequence Simulation

```mermaid
flowchart TD
    Start([Start]) --> Init["Set Account: Initial Balance = 15,000, Min Balance = 500, Daily Limit = 20,000, Tx Limit = 10,000"]
    Init --> NextTx[/"Read Next Transaction (Type, Amount)"/]
    NextTx --> ValidateAmount{"Amount > 0 and Amount % 100 == 0?"}
    ValidateAmount -- No --> RejectInvalid["Reject: Invalid Denomination or Amount"]
    
    ValidateAmount -- Yes --> CheckType{"Type == DEPOSIT?"}
    CheckType -- Yes --> ProcessDeposit["Balance = Balance + Amount -> Log SUCCESS"]
    
    CheckType -- No --> CheckTxLimit{"Amount <= 10,000?"}
    CheckTxLimit -- No --> RejectTxLimit["Reject: Exceeds Per-Transaction Limit of Rs. 10,000"]
    CheckTxLimit -- Yes --> CheckDailyLimit{"Daily Withdrawn + Amount <= 20,000?"}
    CheckDailyLimit -- No --> RejectDaily["Reject: Exceeds Daily Withdrawal Limit of Rs. 20,000"]
    CheckDailyLimit -- Yes --> CheckMinBal{"Balance - Amount >= 500?"}
    CheckMinBal -- No --> RejectMinBal["Reject: Insufficient Funds (Violates Minimum Balance)"]
    CheckMinBal -- Yes --> ProcessWithdraw["Balance = Balance - Amount, Daily Withdrawn += Amount -> Log SUCCESS"]
    
    RejectInvalid --> CheckMore{"More Transactions in Queue?"}
    ProcessDeposit --> CheckMore
    RejectTxLimit --> CheckMore
    RejectDaily --> CheckMore
    RejectMinBal --> CheckMore
    ProcessWithdraw --> CheckMore
    
    CheckMore -- Yes --> NextTx
    CheckMore -- No --> PrintAudit[/"Print Formatted Audit Ledger and Final Balance"/]
    PrintAudit --> End([End])
```

---

## Case Study 5: Warehouse Inventory Reconciliation

```mermaid
flowchart TD
    Start([Start]) --> InputStock[/"Input Inventory SKU records: (Code, Name, Opening, Inward, Outward, Physical, Reorder, MaxCap)"/]
    InputStock --> LoopSKU["For each inventory SKU record"]
    LoopSKU --> CalcExpected["Expected Book Stock = Opening + Inward - Outward"]
    CalcExpected --> CalcVariance["Variance = Physical Count - Expected Book Stock"]
    
    CalcVariance --> DiscrepancyCheck{"abs(Variance) >= 5?"}
    DiscrepancyCheck -- Yes --> ShrinkageCheck{"Variance < 0?"}
    ShrinkageCheck -- Yes --> FlagLoss["Flag: DISCREPANCY - Stock Shrinkage / Unrecorded Outflow"]
    ShrinkageCheck -- No --> FlagSurplus["Flag: DISCREPANCY - Physical Stock Surplus"]
    DiscrepancyCheck -- No --> FlagMatched["Flag: MATCHED - Variance within normal tolerance"]
    
    FlagLoss --> ReorderCheck{"Physical Count <= Reorder Buffer?"}
    FlagSurplus --> ReorderCheck
    FlagMatched --> ReorderCheck
    
    ReorderCheck -- Yes --> FlagReorder["Alert: REORDER REQUIRED - Replenish to Max Capacity"]
    ReorderCheck -- No --> StockHealthy["Alert: STOCK ADEQUATE"]
    
    FlagReorder --> MoreSKU{"More SKU Records?"}
    StockHealthy --> MoreSKU
    MoreSKU -- Yes --> LoopSKU
    MoreSKU -- No --> OutputAudit[/"Print Stock Reconciliation Table and Discrepancy Report"/]
    OutputAudit --> End([End])
```

---

## Case Study 6: Student Performance Trend Analysis

```mermaid
flowchart TD
    Start([Start]) --> InputCohort[/"Input Student Cohort Exam Matrices: (Name, Scores across Mid-1, Mid-2, Pre-Final, Semester End)"/]
    InputCohort --> LoopStudent["For each student in cohort"]
    LoopStudent --> CalcStats["Compute Mean Score, Lowest Score, Highest Score, and Net Delta (Final - First)"]
    
    CalcStats --> ClassifyTrend{"Net Delta >= 5 and Scores Improving?"}
    ClassifyTrend -- Yes --> TierImprover["Classification: Consistent Improver"]
    ClassifyTrend -- No --> CheckDecline{"Net Delta <= -5 and Scores Dropping?"}
    CheckDecline -- Yes --> TierDeclining["Classification: Declining Performance"]
    CheckDecline -- No --> TierInconsistent["Classification: Inconsistent / Steady"]
    
    TierImprover --> WeakCheck{"Any Exam Score < 50?"}
    TierDeclining --> WeakCheck
    TierInconsistent --> WeakCheck
    
    WeakCheck -- Yes --> FlagRemedial["Flag: Remedial Academic Support Required"]
    WeakCheck -- No --> FlagGood["Flag: Satisfactory Progression"]
    
    FlagRemedial --> MoreStudents{"More Students?"}
    FlagGood --> MoreStudents
    MoreStudents -- Yes --> LoopStudent
    MoreStudents -- No --> OutputReport[/"Display Longitudinal Cohort Performance Summary"/]
    OutputReport --> End([End])
```

---

## Case Study 7: Student Timetable Conflict Detection

```mermaid
flowchart TD
    Start([Start]) --> InputSchedule[/"Input Course Schedules: (Code, Name, Day, Start Period, End Period, Room, Instructor, Section)"/]
    InputSchedule --> PairwiseLoop["Iterate all pairwise combinations (Session i, Session j) where i < j"]
    PairwiseLoop --> CheckDay{"Day i == Day j?"}
    CheckDay -- No --> NextPair["Continue to next pair"]
    
    CheckDay -- Yes --> CheckOverlap{"Start_i < End_j and Start_j < End_i?"}
    CheckOverlap -- No --> NextPair
    
    CheckOverlap -- Yes --> CheckRoom{"Room i == Room j?"}
    CheckRoom -- Yes --> LogRoomClash["Log Conflict: Room Double-Booking"]
    CheckRoom -- No --> CheckInst{"Instructor i == Instructor j?"}
    CheckInst -- Yes --> LogInstClash["Log Conflict: Instructor Simultaneous Teaching"]
    CheckInst -- No --> CheckSec{"Section i == Section j?"}
    CheckSec -- Yes --> LogSecClash["Log Conflict: Student Section Schedule Clash"]
    CheckSec -- No --> NextPair
    
    LogRoomClash --> NextPair
    LogInstClash --> NextPair
    LogSecClash --> NextPair
    
    NextPair --> MorePairs{"More schedule pairs to compare?"}
    MorePairs -- Yes --> PairwiseLoop
    MorePairs -- No --> ConflictReport[/"Print Timetable Conflict Audit Report"/]
    ConflictReport --> End([End])
```

---

## Case Study 8: Repeated Transaction Detection

```mermaid
flowchart TD
    Start([Start]) --> InputTxns[/"Input Financial Transaction Records: (ID, Account Number, Amount, Timestamp Minute, Channel)"/]
    InputTxns --> HighValCheck["For each transaction i: Check if Amount >= 50,000"]
    HighValCheck --> FlagHighVal["Flag: High-Value Anomaly (> Rs. 50,000)"]
    
    FlagHighVal --> PairwiseScan["Pairwise Scan (Txn i, Txn j) where i < j"]
    PairwiseScan --> DuplicateCheck{"Account i == Account j and Amount i == Amount j and abs(Time_i - Time_j) <= 5?"}
    DuplicateCheck -- Yes --> FlagDup["Flag: Potential Duplicate Debit / Replay Fraud"]
    DuplicateCheck -- No --> VelocityCheck{"Account i == Account j and abs(Time_i - Time_j) <= 15?"}
    
    VelocityCheck -- Yes --> IncrementBurst["Increment Short-Interval Velocity Counter"]
    VelocityCheck -- No --> NextTxPair["Next Pair"]
    IncrementBurst --> NextTxPair
    FlagDup --> NextTxPair
    
    NextTxPair --> BurstThreshold{"Velocity Count > 3 within 15 minutes?"}
    BurstThreshold -- Yes --> FlagBurst["Flag: Transaction Burst Velocity Anomaly"]
    BurstThreshold -- No --> MoreTxns{"More Transactions to Evaluate?"}
    FlagBurst --> MoreTxns
    
    MoreTxns -- Yes --> PairwiseScan
    MoreTxns -- No --> OutputFraudReport[/"Generate Suspicious Transaction Audit Statement"/]
    OutputFraudReport --> End([End])
```

---

## Case Study 9: Student Marks Matrix Analysis

```mermaid
flowchart TD
    Start([Start]) --> InputMatrix[/"Input Student-Subject Marks Matrix (5 Students x 4 Subjects)"/]
    InputMatrix --> RowAnalysis["Row-Wise Iteration: Compute Student Total, Percentage, and Letter Grade"]
    RowAnalysis --> GradeBranch{"Percentage >= 75%?"}
    GradeBranch -- Yes --> GradeA["Grade = A+ (Distinction)"]
    GradeBranch -- No --> GradeBCheck{"Percentage >= 60%?"}
    GradeBCheck -- Yes --> GradeB["Grade = A (First Class)"]
    GradeBCheck -- No --> GradeCCheck{"Percentage >= 50%?"}
    GradeCCheck -- Yes --> GradeC["Grade = B (Second Class)"]
    GradeCCheck -- No --> GradeFail["Grade = F (Needs Improvement)"]
    
    GradeA --> ColAnalysis["Column-Wise Iteration: Compute Subject Mean, Highest Mark, and Lowest Mark"]
    GradeB --> ColAnalysis
    GradeC --> ColAnalysis
    GradeFail --> ColAnalysis
    
    ColAnalysis --> WeakSubjCheck{"Subject Average < 60%?"}
    WeakSubjCheck -- Yes --> FlagWeakSubject["Flag Subject: Curriculum Review Alert (Low Class Average)"]
    WeakSubjCheck -- No --> SubjectHealthy["Subject Performance Healthy"]
    
    FlagWeakSubject --> GlobalRank["Sort Students by Aggregate Total to Identify Class Topper"]
    SubjectHealthy --> GlobalRank
    GlobalRank --> PrintMatrix[/"Print Full Marks Matrix, Subject Analytics & Rank Table"/]
    PrintMatrix --> End([End])
```

---

## Case Study 10: Tuple-Based Product Catalogue Audit

```mermaid
flowchart TD
    Start([Start]) --> InputCatalogue[/"Input Catalogue Tuples: (PID, Name, Category, Price, Stock, Reorder Level)"/]
    InputCatalogue --> LoopTuples["Iterate through each immutable catalogue tuple"]
    LoopTuples --> ValidateSchema{"PID valid and Price > 0 and Stock >= 0 and Reorder >= 0?"}
    
    ValidateSchema -- No --> Quarantine["Quarantine Tuple in Anomaly Log with Validation Error"]
    ValidateSchema -- Yes --> CalcValuation["Item Valuation = Price * Stock Qty"]
    CalcValuation --> AccumulateTotals["Add to Total Inventory Valuation and Category Breakdown"]
    
    AccumulateTotals --> StockoutCheck{"Stock Qty <= Reorder Level?"}
    StockoutCheck -- Yes --> ReplenishAlert["Flag: REPLENISHMENT REQUIRED -> Compute Requisition Cost"]
    StockoutCheck -- No --> StockSufficient["Status: Stock Level Adequate"]
    
    Quarantine --> MoreTuples{"More Catalogue Tuples?"}
    ReplenishAlert --> MoreTuples
    StockSufficient --> MoreTuples
    
    MoreTuples -- Yes --> LoopTuples
    MoreTuples -- No --> OutputCatalogueReport[/"Generate Catalogue Audit Summary, Valuations & Purchase Orders"/]
    OutputCatalogueReport --> End([End])
```
