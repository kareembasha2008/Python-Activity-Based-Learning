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
