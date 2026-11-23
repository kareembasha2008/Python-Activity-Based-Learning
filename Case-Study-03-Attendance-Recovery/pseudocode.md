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
