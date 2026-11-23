# Case Study 07: Student Timetable Conflict Detection - Assumptions and Constraints

## Assumptions & Operational Rules

- Lectures and labs are assigned within integer period intervals (e.g., Periods 1 through 7).
- Schedule clashes can only occur between sessions scheduled on the same calendar day.
- An interval [s1, e1] and [s2, e2] collide if and only if max(s1, s2) < min(e1, e2).
