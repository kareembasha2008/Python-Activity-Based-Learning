# Algorithms and Pseudocode

This document provides formal step-by-step algorithms and pseudocode for all 10 case studies in the **Python Activity-Based Learning** project. All implementations adhere strictly to introductory first-year programming concepts without external libraries or object-oriented programming.

---

## Case Study 1: Progressive Electricity Billing

### Problem Description
# Case Study 01: Progressive Electricity Billing
**Reference:** Case Study 2 from College Circular (100 Case Studies)

## Problem Statement

Electricity utility boards implement tiered progressive tariff structures to encourage energy conservation and ensure equitable pricing across socio-economic segments. Low consumption households pay lower unit tariffs, while heavy consumption tiers attract higher progressive rates. Furthermore, utility billing engines must compute monthly fixed infrastructure charges, apply regulatory surcharges during peak consumption spikes, and provide promotional rebates for low consumption or prompt green billing.

In addition to individual monthly bill calculation, consumers and regulatory authorities require historical multi-month consumption trend analysis to identify abnormal energy surges (e.g., equipment faults, unauthorized load extensions, or seasonal spikes exceeding 25%), calculate average expenditures, and support household budgeting.

### Algorithm
# Case Study 01: Progressive Electricity Billing - Algorithm

## Step-by-Step Algorithm

1. Start the program and initialize tariff constants and month arrays.
2. Input monthly consumption units for each billing cycle.
3. Compute energy charges progressively across the four tariff slabs using conditional branching.
4. If units > 300, calculate surcharge = 0.05 * energy charges; otherwise surcharge = 0.
5. Compute gross total = energy charges + fixed charge (Rs. 75.00) + surcharge.
6. If units <= 150, calculate rebate = 0.02 * gross total; otherwise rebate = 0.
7. Compute net payable bill = gross total - rebate.
8. Compare consumption of current month with previous month and calculate percentage change.
9. If percentage increase >= 25%, flag an 'ANOMALY SURGE' alert.
10. Display itemized monthly bills, cumulative bill, average monthly units, and conclude.

### Pseudocode
# Case Study 01: Progressive Electricity Billing - Structured Pseudocode

```text
BEGIN Progressive_Electricity_Billing
    CONSTANT FIXED_CHARGE = 75.00
    INPUT monthly_units_list
    
    FOR EACH month, units IN monthly_units_list DO:
        IF units <= 100 THEN
            energy_charge = units * 2.50
        ELSE IF units <= 200 THEN
            energy_charge = (100 * 2.50) + ((units - 100) * 3.75)
        ELSE IF units <= 400 THEN
            energy_charge = (100 * 2.50) + (100 * 3.75) + ((units - 200) * 5.20)
        ELSE
            energy_charge = (100 * 2.50) + (100 * 3.75) + (200 * 5.20) + ((units - 400) * 6.80)
        END IF
        
        IF units > 300 THEN
            surcharge = 0.05 * energy_charge
        ELSE
            surcharge = 0.0
        END IF
        
        gross_bill = energy_charge + FIXED_CHARGE + surcharge
        
        IF units <= 150 THEN
            rebate = 0.02 * gross_bill
        ELSE
            rebate = 0.0
        END IF
        
        net_payable = gross_bill - rebate
        
        IF previous_month_exists THEN
            pct_change = ((units - prev_units) / prev_units) * 100
            IF pct_change >= 25.0 THEN
                OUTPUT "Warning: Abnormal increase detected!"
            END IF
        END IF
        
        OUTPUT month, units, energy_charge, surcharge, rebate, net_payable
    END FOR
END
```

---

## Case Study 2: Retail Billing with Multiple Discount Rules

### Problem Description
# Case Study 02: Retail Billing with Multiple Discount Rules
**Reference:** Case Study 7 from College Circular (100 Case Studies)

## Problem Statement

Commercial retail point-of-sale (POS) systems handle diverse product lines, differentiated taxation slabs, quantity scaling, and tiered promotional discounting. Retailers must compute category-specific Goods and Services Tax (GST) while applying threshold item-level discounts, progressive cart-level reductions, and enforcing strict regulatory concession caps to safeguard operating margins.

A computerized billing program must accurately itemize each product, compute statutory taxes (e.g. 5% for groceries, 12% for apparel, 18% for consumer electronics), evaluate high-value item threshold discounts, apply store-wide cart savings, and enforce maximum concession caps (Rs. 1500) to output an audited fiscal invoice.

### Algorithm
# Case Study 02: Retail Billing with Multiple Discount Rules - Algorithm

## Step-by-Step Algorithm

1. Start and input product tuples containing (Name, Category, Price, Quantity).
2. For each product, compute item subtotal = Price * Quantity.
3. If subtotal > 2000.0, compute item discount = 5% of subtotal; otherwise 0.
4. Determine tax percentage based on category ('G' -> 5%, 'C' -> 12%, 'E' -> 18%).
5. Compute taxable line amount = subtotal - item discount, and compute line tax.
6. Accumulate cart base total and total item-level discounts.
7. Evaluate cart total against thresholds: >10000 yields 15% discount, >5000 yields 10% discount.
8. Compute preliminary total discount = item discounts + cart discount.
9. If preliminary total discount > Rs. 1500, cap final discount at Rs. 1500.
10. Compute grand total = cart base - final discount + total taxes, print itemized invoice, and end.

### Pseudocode
# Case Study 02: Retail Billing with Multiple Discount Rules - Structured Pseudocode

```text
BEGIN Retail_Billing_System
    MAX_CONCESSION_CAP = 1500.0
    INPUT items_list (name, category, price, qty)
    cart_base = 0.0
    total_item_disc = 0.0

    FOR EACH item IN items_list DO:
        subtotal = item.price * item.qty
        cart_base = cart_base + subtotal
        
        IF subtotal > 2000.0 THEN
            item_disc = 0.05 * subtotal
        ELSE
            item_disc = 0.0
        END IF
        total_item_disc = total_item_disc + item_disc
        
        tax_rate = GET_TAX_RATE(item.category)
        line_tax = (tax_rate / 100) * (subtotal - item_disc)
        accumulate total_tax
    END FOR

    IF cart_base > 10000.0 THEN
        cart_disc = 0.15 * (cart_base - total_item_disc)
    ELSE IF cart_base > 5000.0 THEN
        cart_disc = 0.10 * (cart_base - total_item_disc)
    ELSE
        cart_disc = 0.0
    END IF

    prelim_disc = total_item_disc + cart_disc
    IF prelim_disc > MAX_CONCESSION_CAP THEN
        final_disc = MAX_CONCESSION_CAP
    ELSE
        final_disc = prelim_disc
    END IF

    grand_total = cart_base - final_disc + total_tax
    OUTPUT itemized_invoice, summary, grand_total
END
```

---

## Case Study 3: Attendance Recovery Computation

### Problem Description
# Case Study 03: Attendance Recovery Computation
**Reference:** Case Study 12 from College Circular (100 Case Studies)

## Problem Statement

Colleges and universities enforce strict minimum attendance thresholds (typically 75% or 80%) as a mandatory prerequisite for examination eligibility. When students encounter medical emergencies, sports leaves, or unexcused absences, their attendance percentage drops below the regulatory threshold. 

Students and academic advisors need an algorithmic decision-support tool that calculates the current attendance status and computes the exact minimum number of consecutive future classes that must be attended to restore eligibility. Furthermore, the tool must evaluate whether recovery is mathematically possible given the finite number of classes remaining in the academic semester, or calculate the safe absence allowance if current attendance exceeds the threshold.

### Algorithm
# Case Study 03: Attendance Recovery Computation - Algorithm

## Step-by-Step Algorithm

1. Start and input Subject, Total Conducted Classes, Attended Classes, Target %, and Total Semester Classes.
2. Validate that attended <= conducted and conducted > 0.
3. Compute current attendance percentage = (Attended / Conducted) * 100.
4. Compute remaining classes in semester = Total Scheduled - Total Conducted.
5. If current percentage < Target Percentage:
6.   Calculate required consecutive classes: x = ceil((Target * Conducted - 100 * Attended) / (100 - Target)).
7.   If x <= remaining classes, set Status = 'RECOVERABLE FEASIBLE'.
8.   Else set Status = 'CRITICAL DEFICIT (Unrecoverable)'.
9. Else (current percentage >= Target):
10.   Calculate safe absence allowance: m = floor((Attended - Target * Conducted) / Target).
11. Display comprehensive academic advisory report and terminate.

### Pseudocode
# Case Study 03: Attendance Recovery Computation - Structured Pseudocode

```text
BEGIN Attendance_Recovery_Engine
    INPUT subject_name, conducted, attended, target_pct, total_scheduled
    
    IF attended > conducted OR conducted <= 0 THEN
        OUTPUT "Error: Invalid Input Values"
        EXIT
    END IF
    
    current_pct = (attended / conducted) * 100.0
    remaining_classes = total_scheduled - conducted
    target_frac = target_pct / 100.0
    
    IF current_pct < target_pct THEN
        numerator = (target_frac * conducted) - attended
        denominator = 1.0 - target_frac
        consecutive_needed = CEIL(numerator / denominator)
        
        IF consecutive_needed <= remaining_classes THEN
            status = "FEASIBLE RECOVERY"
            action = "Must attend next " + consecutive_needed + " classes"
        ELSE
            status = "CRITICAL DEFICIT"
            action = "Deficit cannot be cleared in remaining classes"
        END IF
    ELSE
        status = "ELIGIBLE"
        margin = (attended - (target_frac * conducted)) / target_frac
        safe_miss = FLOOR(margin)
        action = "Eligible. Safe to miss up to " + safe_miss + " classes"
    END IF
    
    OUTPUT subject_name, current_pct, status, action
END
```

---

## Case Study 4: ATM Transaction Sequence Simulation

### Problem Description
# Case Study 04: ATM Transaction Sequence Simulation
**Reference:** Case Study 13 from College Circular (100 Case Studies)

## Problem Statement

Automated Teller Machines (ATMs) operate as critical transactional endpoints in retail banking, requiring strict adherence to security protocols, currency denomination rules, and regulatory limits. An ATM terminal must process an arbitrary sequence of credit (deposit) and debit (withdrawal) operations while protecting against overdraft violations, preserving required minimum balances, and enforcing per-transaction and daily cumulative caps.

A software simulation must process transactions sequentially, maintain a live ledger of available funds, validate cash dispensing denominations (multiples of Rs. 100), reject unauthorized operations with clear audit reasons, and output an immutable passbook statement.

### Algorithm
# Case Study 04: ATM Transaction Sequence Simulation - Algorithm

## Step-by-Step Algorithm

1. Start and initialize current balance with opening balance, and set daily withdrawal total to 0.
2. Input a stream of transaction tuples: (TxnID, Type, Amount).
3. For each transaction in stream:
4.   If Amount <= 0, reject with 'Invalid Amount'.
5.   If Type is DEPOSIT: Add amount to balance, log SUCCESS.
6.   If Type is WITHDRAWAL:
7.     Check if Amount is multiple of 100; if not, reject.
8.     Check if Amount > Single Limit (10000); if so, reject.
9.     Check if daily withdrawn + Amount > Daily Limit (25000); if so, reject.
10.     Check if balance - Amount < Minimum Balance (1000); if so, reject.
11.     If all checks pass: balance = balance - Amount, daily withdrawn += Amount, log SUCCESS.
12. Format and display complete chronological audit passbook, and end.

### Pseudocode
# Case Study 04: ATM Transaction Sequence Simulation - Structured Pseudocode

```text
BEGIN ATM_Transaction_Simulator
    MIN_BALANCE = 1000.0
    DAILY_LIMIT = 25000.0
    SINGLE_LIMIT = 10000.0
    
    balance = initial_balance
    daily_withdrawn = 0.0

    FOR EACH (txn_id, txn_type, amount) IN transaction_stream DO:
        IF amount <= 0 THEN
            LOG_REJECT(txn_id, "Negative or zero amount")
        ELSE IF txn_type == "DEPOSIT" THEN
            balance = balance + amount
            LOG_SUCCESS(txn_id, amount, balance)
        ELSE IF txn_type == "WITHDRAWAL" THEN
            IF amount MOD 100 != 0 THEN
                LOG_REJECT(txn_id, "Must be multiple of 100")
            ELSE IF amount > SINGLE_LIMIT THEN
                LOG_REJECT(txn_id, "Exceeds single txn limit")
            ELSE IF (daily_withdrawn + amount) > DAILY_LIMIT THEN
                LOG_REJECT(txn_id, "Exceeds daily withdrawal limit")
            ELSE IF (balance - amount) < MIN_BALANCE THEN
                LOG_REJECT(txn_id, "Minimum balance breach")
            ELSE
                balance = balance - amount
                daily_withdrawn = daily_withdrawn + amount
                LOG_SUCCESS(txn_id, amount, balance)
            END IF
        END IF
    END FOR
    OUTPUT audit_statement, final_balance
END
```

---

## Case Study 5: Warehouse Inventory Reconciliation

### Problem Description
# Case Study 05: Warehouse Inventory Reconciliation
**Reference:** Case Study 14 from College Circular (100 Case Studies)

## Problem Statement

Supply chain warehouses maintain high-volume inventory records tracking opening balances, consignments received, customer dispatches, and physical floor counts. Inventory shrinkage (resulting from pilferage, misplacement, or administrative damage) and unlogged surplus introduce serious financial variances if left unmonitored.

A robust inventory reconciliation program must compare book inventory (Opening + Inward - Outward) against actual physical cycle counts across product lines, compute shrinkage or surplus variances, and trigger replenishment purchase orders when stock levels fall below critical reorder safety buffers.

### Algorithm
# Case Study 05: Warehouse Inventory Reconciliation - Algorithm

## Step-by-Step Algorithm

1. Start and input product tuples: (SKU, Name, Opening, Incoming, Dispatched, Physical, ReorderLevel, MaxCapacity).
2. For each product record:
3.   Calculate Expected Closing Stock = Opening + Incoming - Dispatched.
4.   Calculate Discrepancy = Physical Stock - Expected Closing Stock.
5.   If Discrepancy < 0: Classify as 'SHRINKAGE / LOSS' and add to total shrinkage.
6.   If Discrepancy > 0: Classify as 'SURPLUS / UNLOGGED' and add to total surplus.
7.   If Discrepancy == 0: Classify as 'BALANCED'.
8.   Check if Physical Stock <= ReorderLevel:
9.     If True: Set Reorder Flag and compute Units to Order = MaxCapacity - Physical Stock.
10.     If False: Set Reorder Flag = 'ADEQUATE'.
11. Format and output reconciliation statement, cumulative shrinkage, and total replenishment requirements.

### Pseudocode
# Case Study 05: Warehouse Inventory Reconciliation - Structured Pseudocode

```text
BEGIN Warehouse_Inventory_Reconciliation
    INPUT inventory_records (code, name, opening, incoming, dispatched, physical, reorder_lvl, max_cap)
    total_shrinkage = 0
    total_surplus = 0
    total_reorder = 0

    FOR EACH product IN inventory_records DO:
        expected = product.opening + product.incoming - product.dispatched
        discrepancy = product.physical - expected
        
        IF discrepancy < 0 THEN
            status = "SHRINKAGE / LOSS"
            total_shrinkage = total_shrinkage + ABS(discrepancy)
        ELSE IF discrepancy > 0 THEN
            status = "SURPLUS / UNLOGGED"
            total_surplus = total_surplus + discrepancy
        ELSE
            status = "BALANCED"
        END IF
        
        IF product.physical <= product.reorder_lvl THEN
            order_qty = product.max_cap - product.physical
            reorder_status = "REORDER (" + order_qty + " units)"
            total_reorder = total_reorder + order_qty
        ELSE
            reorder_status = "ADEQUATE"
        END IF
        
        OUTPUT product.code, product.name, expected, product.physical, discrepancy, status, reorder_status
    END FOR
    OUTPUT total_shrinkage, total_surplus, total_reorder
END
```

---

## Case Study 6: Student Performance Trend Analysis

### Problem Description
# Case Study 06: Student Performance Trend Analysis
**Reference:** Case Study 17 from College Circular (100 Case Studies)

## Problem Statement

Evaluating student academic achievement solely on single end-semester examinations fails to capture learning trajectories, developmental progress, and subject-specific learning barriers. Modern outcome-based education (OBE) requires tracking student assessment scores across multiple sequential examinations (Internal Tests, Mid-Semesters, and Final Assessments).

An educational analytics program must process sequential score vectors, compute subject-wise averages, determine performance trajectories (Steadily Improving, Declining, or Fluctuating), identify chronic weak subjects (< 45%), and categorize students into actionable institutional support tiers (Outstanding, Progressive Improver, or Academic Remediation).

### Algorithm
# Case Study 06: Student Performance Trend Analysis - Algorithm

## Step-by-Step Algorithm

1. Start and input student records: (Roll, Name, Subjects, [Exam1_Scores, Exam2_Scores, ...]).
2. For each student:
3.   Compute exam-wise overall percentages.
4.   Compute subject-wise averages across all exams.
5.   Identify weak subjects where average < 45% or individual score < 45% repeatedly.
6.   Compute net improvement = Last Exam % - First Exam %.
7.   Evaluate trend: check if scores are strictly increasing, strictly decreasing, or fluctuating.
8.   Classify student based on average percentage, trend, and weak subject count.
9. Output student performance matrix, trend classifications, and remediation alerts.

### Pseudocode
# Case Study 06: Student Performance Trend Analysis - Structured Pseudocode

```text
BEGIN Student_Performance_Trend_Analysis
    INPUT cohort_data (roll, name, subjects, exam_matrices)

    FOR EACH student IN cohort_data DO:
        exam_percentages = []
        FOR EACH exam_scores IN student.exam_matrices DO:
            exam_pct = (SUM(exam_scores) / (num_subjects * 100)) * 100
            exam_percentages.APPEND(exam_pct)
        END FOR
        
        overall_avg = AVERAGE(exam_percentages)
        net_diff = exam_percentages[last] - exam_percentages[0]
        
        weak_subjects = []
        FOR EACH subject IN subjects DO:
            sub_avg = AVERAGE_SUBJECT_SCORE(student, subject)
            IF sub_avg < 45.0 THEN
                weak_subjects.APPEND(subject)
            END IF
        END FOR
        
        IF net_diff >= 8.0 THEN
            trend = "Progressive Improver"
        ELSE IF net_diff < -3.0 AND IS_DECREASING(exam_percentages) THEN
            trend = "Declining"
        ELSE
            trend = "Stable / Consistent"
        END IF
        
        IF overall_avg >= 75.0 AND trend != "Declining" THEN
            tier = "Consistently Outstanding"
        ELSE IF overall_avg < 50.0 OR LEN(weak_subjects) >= 2 THEN
            tier = "Academic Remediation Required"
        ELSE
            tier = "Consistent Performer"
        END IF
        
        OUTPUT student.roll, student.name, exam_percentages, trend, tier, weak_subjects
    END FOR
END
```

---

## Case Study 7: Student Timetable Conflict Detection

### Problem Description
# Case Study 07: Student Timetable Conflict Detection
**Reference:** Case Study 23 from College Circular (100 Case Studies)

## Problem Statement

Academic scheduling across engineering institutions is a complex multi-dimensional constraint satisfaction challenge. Department timetables allocate hundreds of courses across finite physical laboratories, lecture halls, and faculty instructors while serving multiple student sections.

A scheduling clash occurs when: (1) a student section is simultaneously scheduled for two separate courses, (2) two courses are assigned to the exact same room during overlapping period intervals, or (3) an instructor is assigned to teach multiple classes concurrently. An automated timetable audit tool must process course schedule records represented by strings and tuples, detect all overlapping conflicts, and certify timetable integrity.

### Algorithm
# Case Study 07: Student Timetable Conflict Detection - Algorithm

## Step-by-Step Algorithm

1. Start and input proposed schedule tuples: (CourseCode, Name, Day, Start, End, Room, Instructor, Section).
2. Initialize an empty list of detected clashes.
3. Iterate through all pairs of scheduled sessions (session_i, session_j) where i < j.
4. If session_i.Day equals session_j.Day:
5.   Check if period intervals overlap: max(Start_i, Start_j) < min(End_i, End_j).
6.   If overlap exists:
7.     If Section_i == Section_j -> Log SECTION STUDENT CLASH.
8.     If Room_i == Room_j -> Log ROOM DOUBLE-BOOKING CLASH.
9.     If Instructor_i == Instructor_j -> Log FACULTY TIME OVERLAP CLASH.
10. If clash list is empty, certify schedule as APPROVED; otherwise, output all conflict alerts.

### Pseudocode
# Case Study 07: Student Timetable Conflict Detection - Structured Pseudocode

```text
BEGIN Timetable_Conflict_Detector
    INPUT schedule_tuples (code, name, day, start, end, room, instructor, section)
    clashes = []

    FOR i = 0 TO LENGTH(schedule_tuples) - 1 DO:
        FOR j = i + 1 TO LENGTH(schedule_tuples) DO:
            rec1 = schedule_tuples[i]
            rec2 = schedule_tuples[j]
            
            IF rec1.day == rec2.day THEN
                IF MAX(rec1.start, rec2.start) < MIN(rec1.end, rec2.end) THEN
                    IF rec1.section == rec2.section THEN
                        clashes.APPEND("SECTION CLASH", rec1, rec2)
                    END IF
                    IF rec1.room == rec2.room THEN
                        clashes.APPEND("ROOM DOUBLE-BOOKING", rec1, rec2)
                    END IF
                    IF rec1.instructor == rec2.instructor THEN
                        clashes.APPEND("FACULTY OVERLAP", rec1, rec2)
                    END IF
                END IF
            END IF
        END FOR
    END FOR

    IF LENGTH(clashes) == 0 THEN
        OUTPUT "APPROVED: Timetable has zero conflicts."
    ELSE
        OUTPUT "REJECTED: Conflicts detected", clashes
    END IF
END
```

---

## Case Study 8: Repeated Transaction Detection

### Problem Description
# Case Study 08: Repeated Transaction Detection
**Reference:** Case Study 28 from College Circular (100 Case Studies)

## Problem Statement

Financial transaction processing systems face continuous exposure to payment replay errors, duplicate billing debits, and fraud attacks. A common indication of point-of-sale terminal malfunction or malicious replay attack is when the exact same account is debited for the identical monetary amount within a short time window (e.g. within 5 minutes).

Additionally, financial compliance rules mandate immediate surveillance of transactions exceeding high-value thresholds (e.g. >= Rs. 50,000) or high velocity bursts (e.g. more than 3 transactions on the same account within a 10-minute window). A fraud detection engine must audit transaction feeds and flag suspicious events with appropriate risk severity levels.

### Algorithm
# Case Study 08: Repeated Transaction Detection - Algorithm

## Step-by-Step Algorithm

1. Start and input transaction stream tuples: (TxnID, Account, Amount, TimeMinutes, Location).
2. Initialize an empty flagged list.
3. For each transaction txn_i:
4.   Initialize flagged = False, reasons = [], severity = 'NORMAL'.
5.   If Amount_i >= 50000: Set flagged = True, append 'High-Value Transaction', severity = 'HIGH'.
6.   Compare with every other transaction txn_j (j != i):
7.     If Account_i == Account_j and Amount_i == Amount_j and abs(Time_i - Time_j) <= 5:
8.       Set flagged = True, append duplicate warning, severity = 'HIGH'.
9.   Count transactions on Account_i occurring within (Time_i - 10) to Time_i:
10.     If count > 3: Set flagged = True, append 'Velocity Anomaly', severity = 'CRITICAL'.
11.   If flagged is True, append txn_i to flagged audit list.
12. Display ledger table, flagged risk anomalies, and end.

### Pseudocode
# Case Study 08: Repeated Transaction Detection - Structured Pseudocode

```text
BEGIN Repeated_Transaction_Detector
    HIGH_VALUE_LIMIT = 50000.0
    DUPLICATE_TIME_WINDOW = 5
    BURST_TIME_WINDOW = 10
    
    INPUT transaction_stream (txn_id, account, amount, time_min, channel)
    suspicious_list = []

    FOR EACH t1 IN transaction_stream DO:
        is_suspicious = FALSE
        reasons = []
        severity = "NORMAL"

        IF t1.amount >= HIGH_VALUE_LIMIT THEN
            is_suspicious = TRUE
            reasons.APPEND("High-Value Exceeds Limit")
            severity = "HIGH"
        END IF

        FOR EACH t2 IN transaction_stream (WHERE t2 != t1) DO:
            IF t1.account == t2.account AND t1.amount == t2.amount THEN
                IF ABS(t1.time_min - t2.time_min) <= DUPLICATE_TIME_WINDOW THEN
                    is_suspicious = TRUE
                    reasons.APPEND("Duplicate Replay with " + t2.txn_id)
                END IF
            END IF
        END FOR

        burst_count = COUNT_TRANSACTIONS(t1.account, window=BURST_TIME_WINDOW)
        IF burst_count > 3 THEN
            is_suspicious = TRUE
            reasons.APPEND("Velocity Anomaly Burst")
            severity = "CRITICAL"
        END IF

        IF is_suspicious THEN
            suspicious_list.APPEND(t1, reasons, severity)
        END IF
    END FOR
    OUTPUT suspicious_list
END
```

---

## Case Study 9: Student Marks Matrix Analysis

### Problem Description
# Case Study 09: Student Marks Matrix Analysis
**Reference:** Case Study 42 from College Circular (100 Case Studies)

## Problem Statement

Institutional evaluation systems manage multi-student, multi-subject academic records naturally modeled as two-dimensional tabular data matrices. A comprehensive marks matrix analysis must evaluate performance along two distinct analytical axes:

1. Row-Wise (Student Performance): Compute individual student aggregates, percentages, academic grades, and merit ranks across the cohort.
2. Column-Wise (Curricular Subject Performance): Compute subject-wise average marks, identify highest and lowest scores, determine subject pass percentages (>= 40%), identify subject toppers, and flag subjects exhibiting poor cohort performance (< 50% class average) for faculty syllabus review.

### Algorithm
# Case Study 09: Student Marks Matrix Analysis - Algorithm

## Step-by-Step Algorithm

1. Start and input student names list, subjects list, and 2D marks matrix.
2. Row-Wise Analysis:
3.   For each student row i, compute total = sum of row scores, percentage = total / M.
4.   Assign letter grade based on percentage (>=85% A+, >=70% A, >=55% B, >=40% C, <40% F).
5.   Sort students by total descending to assign class rank (Rank 1 to N).
6. Column-Wise Analysis:
7.   For each subject column j, extract column score vector.
8.   Compute average, maximum score, minimum score, and count scores >= 40 for pass %.
9.   Identify student(s) who scored maximum mark as subject topper(s).
10.   If column average < 50%, append subject to low-performing curriculum alert list.
11. Display row-wise student rankings, column-wise subject benchmarks, and end.

### Pseudocode
# Case Study 09: Student Marks Matrix Analysis - Structured Pseudocode

```text
BEGIN Student_Marks_Matrix_Analysis
    INPUT student_names, subjects, marks_matrix[N][M]
    
    // 1. Row-Wise Processing
    FOR i = 0 TO N - 1 DO:
        row_sum = SUM(marks_matrix[i])
        pct = (row_sum / (M * 100)) * 100
        grade = ASSIGN_GRADE(pct)
        student_records.APPEND(student_names[i], row_sum, pct, grade)
    END FOR
    ASSIGN_RANKS_BY_TOTAL(student_records)
    
    // 2. Column-Wise Processing
    FOR j = 0 TO M - 1 DO:
        col_scores = []
        FOR i = 0 TO N - 1 DO:
            col_scores.APPEND(marks_matrix[i][j])
        END FOR
        
        sub_avg = AVERAGE(col_scores)
        sub_max = MAX(col_scores)
        sub_min = MIN(col_scores)
        pass_pct = (COUNT_GE(col_scores, 40) / N) * 100
        topper_names = GET_STUDENTS_WITH_SCORE(sub_max, j)
        
        IF sub_avg < 50.0 THEN
            FLAG_FOR_REVIEW(subjects[j])
        END IF
        OUTPUT subjects[j], sub_avg, sub_max, sub_min, pass_pct, topper_names
    END FOR
    OUTPUT class_topper, full_matrix_report
END
```

---

## Case Study 10: Tuple-Based Product Catalogue Audit

### Problem Description
# Case Study 10: Tuple-Based Product Catalogue Audit
**Reference:** Case Study 49 from College Circular (100 Case Studies)

## Problem Statement

E-commerce platforms and inventory management databases rely on immutable catalogue records to ensure data integrity during parallel read operations. In Python, master inventory records can be robustly represented as immutable tuples: `(ProductID, Name, Category, UnitPrice, StockQty, ReorderLevel)`.

Prior to financial inventory valuation and stock replenishment workflows, an automated catalogue audit system must:
1. Validate catalogue tuples against strict structural rules (Product ID format, non-negative stock quantities, positive prices, authorized categories).
2. Compute the cumulative inventory asset valuation for all valid catalogue items: `Sum(UnitPrice * StockQty)`.
3. Generate category-wise asset distribution breakdowns.
4. Detect items requiring urgent stock replenishment where `StockQty <= ReorderLevel` and compute immediate stock deficits.

### Algorithm
# Case Study 10: Tuple-Based Product Catalogue Audit - Algorithm

## Step-by-Step Algorithm

1. Start and input master catalogue tuples: (PID, Name, Category, Price, Stock, Reorder).
2. Initialize valid_records = [], invalid_records = [], reorder_records = [], total_valuation = 0.0.
3. For each product tuple:
4.   Unpack tuple elements.
5.   Validate PID starts with 'PRD' and length >= 6.
6.   Validate Price > 0.
7.   Validate Stock >= 0 and Reorder >= 0.
8.   Validate Category is in authorized list.
9.   If any validation fails: Append tuple and reasons to invalid_records.
10.   If valid:
11.     Compute item valuation = Price * Stock and add to total_valuation.
12.     Update category_valuation accumulator.
13.     If Stock <= Reorder: Flag replenishment alert and compute deficit = Reorder - Stock.
14. Output verified catalogue audit, inventory valuation breakdown, replenishment alerts, and quarantine report.

### Pseudocode
# Case Study 10: Tuple-Based Product Catalogue Audit - Structured Pseudocode

```text
BEGIN Tuple_Product_Catalogue_Audit
    VALID_CATEGORIES = ["HARDWARE", "ELECTRONICS", "STATIONERY", "FURNITURE"]
    INPUT catalogue_tuples
    total_val = 0.0

    FOR EACH item IN catalogue_tuples DO:
        (pid, name, cat, price, stock, reorder) = item
        errors = []
        
        IF NOT STARTS_WITH(pid, "PRD") OR LENGTH(pid) < 6 THEN
            errors.APPEND("Invalid PID format")
        END IF
        IF price <= 0 THEN
            errors.APPEND("Price must be > 0")
        END IF
        IF stock < 0 OR reorder < 0 THEN
            errors.APPEND("Stock and reorder must be >= 0")
        END IF
        IF cat NOT IN VALID_CATEGORIES THEN
            errors.APPEND("Unrecognized category")
        END IF
        
        IF LENGTH(errors) > 0 THEN
            QUARANTINE_RECORD(item, errors)
        ELSE
            item_val = price * stock
            total_val = total_val + item_val
            
            IF stock <= reorder THEN
                deficit = reorder - stock
                FLAG_REPLENISHMENT(pid, name, stock, reorder, deficit)
            END IF
            ADD_VALID_AUDIT(item, item_val)
        END IF
    END FOR
    OUTPUT audit_statement, total_val, category_breakdown, quarantine_log
END
```

---
