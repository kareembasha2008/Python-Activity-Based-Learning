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
