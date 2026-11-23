"""
Case Study 06: Student Performance Trend Analysis
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def analyze_student_performance(student_data):
    """
    Analyzes student scores across multiple sequential assessments:
    - Calculates subject averages and overall percentage.
    - Evaluates performance trend (Improving, Declining, Stable, or Fluctuating).
    - Identifies consistently weak subjects (score < 45%).
    - Classifies student into predefined academic bands:
        Consistently Outstanding (Avg >= 75% & Positive/Stable trend)
        Progressive Improver (Net improvement >= 8%)
        Consistent Performer (Avg >= 60%)
        Academic Remediation Required (Avg < 50% or Critical Weakness)
    """
    results = []

    for student in student_data:
        roll, name, subjects, exam_scores = student
        # exam_scores is a list of lists: exam_scores[exam_idx][subject_idx]
        num_exams = len(exam_scores)
        num_subjects = len(subjects)

        # Subject-wise average across exams
        subject_averages = []
        weak_subjects = []
        for s_idx in range(num_subjects):
            s_total = 0.0
            s_weak_count = 0
            for e_idx in range(num_exams):
                score = exam_scores[e_idx][s_idx]
                s_total += score
                if score < 45.0:
                    s_weak_count += 1
            s_avg = s_total / num_exams
            subject_averages.append((subjects[s_idx], s_avg))
            if s_weak_count >= (num_exams // 2 + 1) or s_avg < 45.0:
                weak_subjects.append(subjects[s_idx])

        # Overall exam-wise aggregate percentages
        exam_percentages = []
        for e_idx in range(num_exams):
            e_total = sum(exam_scores[e_idx])
            e_pct = (e_total / (num_subjects * 100.0)) * 100.0
            exam_percentages.append(e_pct)

        overall_avg = sum(exam_percentages) / num_exams
        net_improvement = exam_percentages[-1] - exam_percentages[0]

        # Trend detection
        is_strictly_improving = True
        is_strictly_declining = True
        for i in range(1, len(exam_percentages)):
            if exam_percentages[i] < exam_percentages[i-1]:
                is_strictly_improving = False
            if exam_percentages[i] > exam_percentages[i-1]:
                is_strictly_declining = False

        if is_strictly_improving and net_improvement > 3.0:
            trend = "Steadily Improving"
        elif is_strictly_declining and net_improvement < -3.0:
            trend = "Declining"
        elif net_improvement >= 8.0:
            trend = "Strong Recovery / Positive"
        elif abs(net_improvement) <= 3.0:
            trend = "Stable / Consistent"
        else:
            trend = "Fluctuating"

        # Classification
        classification = ""
        if overall_avg >= 75.0 and (trend in ["Steadily Improving", "Stable / Consistent"]):
            classification = "Consistently Outstanding"
        elif net_improvement >= 8.0:
            classification = "Progressive Improver"
        elif overall_avg >= 60.0 and len(weak_subjects) == 0:
            classification = "Consistent Performer"
        elif overall_avg < 50.0 or len(weak_subjects) >= 2 or trend == "Declining":
            classification = "Academic Remediation Required"
        else:
            classification = "Moderate Average Performer"

        results.append({
            "roll": roll,
            "name": name,
            "exam_percentages": exam_percentages,
            "overall_avg": overall_avg,
            "net_diff": net_improvement,
            "trend": trend,
            "weak_subjects": weak_subjects,
            "classification": classification
        })

    return results


def main():
    print("=" * 85)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 06: STUDENT MULTI-EXAM PERFORMANCE TREND ANALYSIS")
    print("=" * 85)

    print("\n[INFO] Press Enter on prompt to load academic cohort assessment data.\n")
    choice = input("Do you want to use default demonstration student records? (y/n): ").strip().lower()

    subjects = ["Maths", "Python", "Physics", "English"]

    if choice != 'n':
        # (Roll, Name, Subjects, [Exam1_Scores, Exam2_Scores, Exam3_Scores])
        student_data = [
            ("24CSE01", "Aarav Sharma", subjects, [
                [78, 82, 75, 80],  # Exam 1 (Avg: 78.75)
                [82, 86, 80, 84],  # Exam 2 (Avg: 83.00)
                [88, 92, 85, 89]   # Exam 3 (Avg: 88.50) -> Outstanding & Improving
            ]),
            ("24CSE02", "Bhavna Reddy", subjects, [
                [42, 48, 52, 60],  # Exam 1 (Avg: 50.50)
                [55, 62, 58, 65],  # Exam 2 (Avg: 60.00)
                [68, 74, 65, 72]   # Exam 3 (Avg: 69.75) -> Progressive Improver (+19.25%)
            ]),
            ("24CSE03", "Chirag Verma", subjects, [
                [72, 68, 65, 70],  # Exam 1 (Avg: 68.75)
                [60, 55, 52, 64],  # Exam 2 (Avg: 57.75)
                [48, 42, 38, 50]   # Exam 3 (Avg: 44.50) -> Declining / Remediation Needed
            ]),
            ("24CSE04", "Deepika Roy", subjects, [
                [65, 70, 68, 72],  # Exam 1 (Avg: 68.75)
                [66, 69, 70, 71],  # Exam 2 (Avg: 69.00)
                [68, 72, 69, 73]   # Exam 3 (Avg: 70.50) -> Consistent Performer
            ]),
            ("24CSE05", "Eshwar Teja", subjects, [
                [35, 40, 38, 55],  # Exam 1 (Avg: 42.00)
                [38, 42, 36, 52],  # Exam 2 (Avg: 42.00)
                [32, 38, 35, 50]   # Exam 3 (Avg: 38.75) -> Chronic Weakness / Remediation
            ])
        ]
    else:
        num = int(input("Enter number of students to evaluate: "))
        student_data = []
        for s in range(num):
            roll = input(f"\nStudent {s+1} Roll Number: ").strip()
            name = input(f"Student {s+1} Full Name: ").strip()
            num_exams = int(input("Number of sequential exams held: "))
            exam_scores = []
            for e in range(num_exams):
                print(f"Enter marks for Exam {e+1} in {subjects}:")
                sc = [float(x) for x in input("Space separated marks (e.g. 75 80 65 70): ").split()]
                exam_scores.append(sc)
            student_data.append((roll, name, subjects, exam_scores))

    evaluations = analyze_student_performance(student_data)

    print("\n" + "=" * 95)
    print(f"{'STUDENT PERFORMANCE EVALUATION & PROGRESSION STATEMENT':^95}")
    print("=" * 95)
    print(f"{'Roll No':<9} | {'Student Name':<16} | {'E1 %':<6} | {'E2 %':<6} | {'E3 %':<6} | {'Net Diff':<9} | {'Trend':<18} | {'Classification'}")
    print("-" * 95)

    for st in evaluations:
        e1 = f"{st['exam_percentages'][0]:.1f}"
        e2 = f"{st['exam_percentages'][1]:.1f}" if len(st['exam_percentages']) > 1 else "-"
        e3 = f"{st['exam_percentages'][2]:.1f}" if len(st['exam_percentages']) > 2 else "-"
        diff_str = f"{st['net_diff']:+5.1f}%"

        print(f"{st['roll']:<9} | {st['name']:<16} | {e1:<6} | {e2:<6} | {e3:<6} | {diff_str:<9} | {st['trend']:<18} | {st['classification']}")
        if st["weak_subjects"]:
            print(f"          ↳ Weak Subject Alerts (<45%): {', '.join(st['weak_subjects'])}")

    print("-" * 95)
    print("=" * 95)
    print("                      END OF CASE STUDY 06 REPORT")
    print("=" * 95)


if __name__ == "__main__":
    main()
