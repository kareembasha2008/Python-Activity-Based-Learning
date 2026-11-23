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
