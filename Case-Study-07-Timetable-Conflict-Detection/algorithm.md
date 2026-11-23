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
