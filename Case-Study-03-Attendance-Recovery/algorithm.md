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
