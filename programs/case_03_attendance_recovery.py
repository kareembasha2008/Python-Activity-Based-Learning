"""
Case Study 03: Attendance Recovery Computation
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def analyze_attendance(subject, total_conducted, attended, target_pct, total_scheduled):
    """
    Computes attendance percentage and calculates:
    1. If below target: Minimum consecutive classes needed to attain target.
    2. Feasibility within remaining semester classes.
    3. If at or above target: Number of future classes student can afford to miss.
    """
    if total_conducted <= 0:
        return {"error": "Total conducted classes must be greater than zero."}
    
    if attended > total_conducted or attended < 0:
        return {"error": "Attended classes cannot exceed conducted classes or be negative."}

    current_pct = (attended / total_conducted) * 100.0
    remaining_classes = total_scheduled - total_conducted
    
    # Target in fraction
    t = target_pct / 100.0

    # Scenario 1: Attendance is below threshold
    if current_pct < target_pct:
        # We need (attended + x) / (total_conducted + x) >= t
        # attended + x >= t * total_conducted + t * x
        # x * (1 - t) >= t * total_conducted - attended
        # x >= (t * total_conducted - attended) / (1 - t)
        
        numerator = (t * total_conducted) - attended
        denominator = 1.0 - t
        
        # Calculate ceiling without using math library
        needed_exact = numerator / denominator
        if needed_exact <= 0:
            min_consecutive_needed = 0
        else:
            if needed_exact == int(needed_exact):
                min_consecutive_needed = int(needed_exact)
            else:
                min_consecutive_needed = int(needed_exact) + 1

        is_feasible = (min_consecutive_needed <= remaining_classes)
        max_possible_attended = attended + remaining_classes
        max_achievable_pct = (max_possible_attended / total_scheduled) * 100.0 if total_scheduled > 0 else 0.0

        return {
            "subject": subject,
            "conducted": total_conducted,
            "attended": attended,
            "current_pct": current_pct,
            "target_pct": target_pct,
            "status": "DEFICIT (Shortage)",
            "needed_consecutive": min_consecutive_needed,
            "remaining": remaining_classes,
            "feasible": is_feasible,
            "max_achievable_pct": max_achievable_pct,
            "bunk_allowance": 0
        }
    else:
        # Scenario 2: Attendance is at or above target
        # How many classes can be missed (m) while staying >= target:
        # attended / (total_conducted + m) >= t
        # attended >= t * total_conducted + t * m
        # t * m <= attended - t * total_conducted
        # m <= (attended - t * total_conducted) / t
        
        margin = (attended - (t * total_conducted)) / t
        bunk_allowance = int(margin) if margin > 0 else 0

        return {
            "subject": subject,
            "conducted": total_conducted,
            "attended": attended,
            "current_pct": current_pct,
            "target_pct": target_pct,
            "status": "ELIGIBLE (Satisfactory)",
            "needed_consecutive": 0,
            "remaining": remaining_classes,
            "feasible": True,
            "max_achievable_pct": current_pct,
            "bunk_allowance": bunk_allowance
        }


def main():
    print("=" * 75)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 03: ATTENDANCE RECOVERY & ELIGIBILITY ENGINE")
    print("=" * 75)

    print("\n[INFO] Press Enter on prompt to load academic sample multi-subject records.\n")
    choice = input("Do you want to use default student semester records? (y/n): ").strip().lower()

    if choice != 'n':
        # Subject, Conducted, Attended, Target %, Total Scheduled in Sem
        records = [
            ("Python Programming", 50, 32, 75.0, 70),  # 64% - Deficit
            ("Data Structures", 45, 39, 75.0, 65),     # 86.67% - Eligible
            ("Discrete Mathematics", 40, 24, 75.0, 60),# 60% - Deficit
            ("Computer Organization", 48, 36, 75.0, 65),# 75% - Exact boundary
            ("Digital Logic Design", 52, 22, 75.0, 65)  # 42.3% - Critical Deficit
        ]
    else:
        num = int(input("Enter number of subjects to evaluate: "))
        records = []
        for i in range(num):
            print(f"\n--- Subject {i+1} ---")
            s_name = input("Subject Name: ").strip()
            tot = int(input("Total Classes Conducted So Far: "))
            att = int(input("Classes Attended: "))
            tgt = float(input("Required Threshold Percentage (e.g. 75): "))
            sch = int(input("Total Classes Scheduled for Entire Semester: "))
            records.append((s_name, tot, att, tgt, sch))

    print("\n" + "=" * 80)
    print(f"{'ATTENDANCE RECOVERY AUDIT & ACTION MATRIX':^80}")
    print("=" * 80)
    print(f"{'Subject':<23} | {'Held':<5} | {'Att':<5} | {'Current %':<9} | {'Target':<6} | {'Status':<11} | {'Action'}")
    print("-" * 80)

    for rec in records:
        s_name, tot, att, tgt, sch = rec
        res = analyze_attendance(s_name, tot, att, tgt, sch)
        
        if "error" in res:
            print(f"{s_name:<23} | Error: {res['error']}")
            continue

        action_str = ""
        if res["status"] == "ELIGIBLE (Satisfactory)":
            action_str = f"Safe to miss next {res['bunk_allowance']} classes"
        else:
            if res["feasible"]:
                action_str = f"Must attend next {res['needed_consecutive']} classes (Available: {res['remaining']})"
            else:
                action_str = f"CRITICAL: Needs {res['needed_consecutive']} classes, but only {res['remaining']} left!"

        print(f"{res['subject']:<23} | {res['conducted']:<5} | {res['attended']:<5} | {res['current_pct']:<8.2f}% | {res['target_pct']:<5.1f}% | {res['status'][:11]:<11} | {action_str}")

    print("-" * 80)
    print("=" * 80)
    print("                      END OF CASE STUDY 03 REPORT")
    print("=" * 80)


if __name__ == "__main__":
    main()
