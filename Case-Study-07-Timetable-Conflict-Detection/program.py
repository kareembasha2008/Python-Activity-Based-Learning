"""
Case Study 07: Student Timetable Conflict Detection
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def is_time_overlapping(start1, end1, start2, end2):
    """
    Checks if two time intervals [start1, end1] and [start2, end2] overlap.
    Assumes intervals are in period indices (e.g., 1 to 7) or 24-hr format (e.g. 9 to 11).
    Two periods overlap if: max(start1, start2) < min(end1, end2)
    """
    return max(start1, start2) < min(end1, end2)


def audit_timetable(schedule_records):
    """
    Validates a timetable represented by tuples:
      (CourseCode, CourseName, Day, StartPeriod, EndPeriod, Room, Instructor, Section)
    
    Detects 3 critical conflict types:
    1. Section / Student Overlap: Same Section scheduled for 2 courses at the same time on the same day.
    2. Room Clashes: Two distinct courses scheduled in the same Room at the same time on the same day.
    3. Faculty Clashes: Same Instructor assigned to teach multiple courses at the same time on the same day.
    """
    clashes = []
    num_records = len(schedule_records)

    for i in range(num_records):
        for j in range(i + 1, num_records):
            c1, name1, day1, s1, e1, room1, inst1, sec1 = schedule_records[i]
            c2, name2, day2, s2, e2, room2, inst2, sec2 = schedule_records[j]

            # Clashes can only occur on the same day
            if day1.upper() == day2.upper():
                if is_time_overlapping(s1, e1, s2, e2):
                    # Check 1: Same Section Conflict
                    if sec1.upper() == sec2.upper():
                        clashes.append({
                            "type": "SECTION STUDENT CLASH",
                            "day": day1,
                            "time": f"Period {s1}-{e1} vs {s2}-{e2}",
                            "item1": f"{c1} ({name1})",
                            "item2": f"{c2} ({name2})",
                            "resource": f"Section {sec1}",
                            "severity": "CRITICAL"
                        })
                    
                    # Check 2: Room Double-Booking
                    if room1.upper() == room2.upper():
                        clashes.append({
                            "type": "ROOM DOUBLE-BOOKING",
                            "day": day1,
                            "time": f"Period {s1}-{e1} vs {s2}-{e2}",
                            "item1": f"{c1} (Sec {sec1})",
                            "item2": f"{c2} (Sec {sec2})",
                            "resource": f"Room {room1}",
                            "severity": "HIGH"
                        })

                    # Check 3: Faculty Double-Booking
                    if inst1.upper() == inst2.upper():
                        clashes.append({
                            "type": "FACULTY TIME OVERLAP",
                            "day": day1,
                            "time": f"Period {s1}-{e1} vs {s2}-{e2}",
                            "item1": f"{c1} (Room {room1})",
                            "item2": f"{c2} (Room {room2})",
                            "resource": f"Prof. {inst1}",
                            "severity": "CRITICAL"
                        })

    is_valid = (len(clashes) == 0)
    return is_valid, clashes


def main():
    print("=" * 85)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 07: STUDENT TIMETABLE CONFLICT DETECTION ENGINE")
    print("=" * 85)

    print("\n[INFO] Press Enter on prompt to load academic department master timetable.\n")
    choice = input("Do you want to use default demonstration schedule? (y/n): ").strip().lower()

    if choice != 'n':
        # CourseCode, Name, Day, StartPeriod, EndPeriod, Room, Instructor, Section
        schedule_records = [
            ("CS101", "Python Programming", "Monday", 1, 3, "Lab-1", "Dr. K. Rao", "CSE-A"),
            ("CS102", "Data Structures",    "Monday", 2, 4, "Room-201", "Prof. M. Smith", "CSE-A"), # Clash with CS101 for CSE-A!
            ("CS103", "Digital Logic",      "Monday", 1, 3, "Lab-1", "Dr. P. Varma", "CSE-B"),     # Room Clash with Lab-1!
            ("CS104", "Discrete Maths",     "Monday", 4, 6, "Room-302", "Dr. K. Rao", "CSE-A"),    # No clash for Dr. K. Rao (Periods 1-3 vs 4-6)
            ("CS105", "Computer Networks",  "Tuesday", 1, 2, "Room-105", "Dr. S. Nair", "CSE-B"),
            ("CS106", "Web Technologies",   "Tuesday", 1, 3, "Lab-2", "Dr. S. Nair", "CSE-A"),     # Faculty clash: Dr. S. Nair on Tuesday period 1-2 vs 1-3!
            ("CS107", "Database Systems",   "Tuesday", 3, 5, "Room-105", "Prof. A. Roy", "CSE-B")   # Valid
        ]
    else:
        n = int(input("Enter number of scheduled lecture sessions: "))
        schedule_records = []
        for i in range(n):
            print(f"\n--- Schedule Entry {i+1} ---")
            code = input("Course Code (e.g. CS101): ").strip()
            name = input("Course Name: ").strip()
            day = input("Day of Week (Monday - Friday): ").strip()
            s_period = int(input("Start Period Index (e.g. 1): "))
            e_period = int(input("End Period Index (e.g. 3): "))
            room = input("Room / Lab ID: ").strip()
            inst = input("Instructor Name: ").strip()
            sec = input("Section / Batch (e.g. CSE-A): ").strip()
            schedule_records.append((code, name, day, s_period, e_period, room, inst, sec))

    is_valid, clashes = audit_timetable(schedule_records)

    print("\n" + "=" * 90)
    print(f"{'PROPOSED TIMETABLE SCHEDULE OVERVIEW':^90}")
    print("=" * 90)
    print(f"{'Course':<7} | {'Subject Title':<20} | {'Day':<8} | {'Periods':<8} | {'Room':<9} | {'Faculty':<15} | {'Sec'}")
    print("-" * 90)
    for rec in schedule_records:
        p_range = f"{rec[3]} to {rec[4]}"
        print(f"{rec[0]:<7} | {rec[1]:<20} | {rec[2]:<8} | {p_range:<8} | {rec[5]:<9} | {rec[6]:<15} | {rec[7]}")
    print("-" * 90)

    print("\n" + "=" * 90)
    print(f"{'TIMETABLE VALIDATION AUDIT RESULTS':^90}")
    print("=" * 90)

    if is_valid:
        print("\n>>> CONFLICT STATUS: [APPROVED - ZERO CLASHES]")
        print(">>> All room, faculty, and student section allocations are collision-free!")
    else:
        print(f"\n>>> CONFLICT STATUS: [REJECTED - {len(clashes)} COLLISION(S) DETECTED!]")
        print("-" * 90)
        print(f"{'#':<3} | {'Conflict Type':<24} | {'Day & Time':<20} | {'Entity Affected':<18} | {'Involved Courses'}")
        print("-" * 90)
        for idx, c in enumerate(clashes, start=1):
            courses_str = f"{c['item1']} & {c['item2']}"
            time_str = f"{c['day']} ({c['time']})"
            print(f"{idx:<3} | {c['type']:<24} | {time_str:<20} | {c['resource']:<18} | {courses_str}")
        print("-" * 90)

    print("=" * 90)
    print("                      END OF CASE STUDY 07 REPORT")
    print("=" * 90)


if __name__ == "__main__":
    main()
