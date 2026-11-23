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
