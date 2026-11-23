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
