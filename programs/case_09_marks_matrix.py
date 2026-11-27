"""
Case Study 09: Student Marks Matrix Analysis
Academic Project: Python Activity-Based Learning
Author: [ENTER YOUR FULL NAME] | Roll No: [ENTER YOUR ROLL NUMBER]
College: Dr. RVR & NRI Institute of Technology
Department: Computer Science and Engineering
"""

def analyze_marks_matrix(student_names, subjects, marks_matrix):
    """
    Analyzes 2D nested list / matrix of marks:
      marks_matrix[student_i][subject_j]
    
    Computes:
    1. Row-wise statistics: Total marks, percentage, grade, student rank.
    2. Column-wise statistics: Subject average, highest score, lowest score, pass percentage (>= 40%).
    3. Global metrics: Class topper, subject toppers, subjects with low performance (< 50% average).
    """
    num_students = len(student_names)
    num_subjects = len(subjects)

    # 1. Row-Wise (Student Performance)
    student_summaries = []
    for i in range(num_students):
        name = student_names[i]
        scores = marks_matrix[i]
        total = sum(scores)
        pct = (total / (num_subjects * 100.0)) * 100.0

        if pct >= 85.0:
            grade = "A+ (Distinction)"
        elif pct >= 70.0:
            grade = "A (First Class)"
        elif pct >= 55.0:
            grade = "B (Second Class)"
        elif pct >= 40.0:
            grade = "C (Pass Class)"
        else:
            grade = "F (Remedial / Fail)"

        student_summaries.append({
            "index": i,
            "name": name,
            "scores": scores,
            "total": total,
            "percentage": pct,
            "grade": grade,
            "rank": 0
        })

    # Rank calculation (sort by total descending)
    # Beginner-friendly bubble sort on copy
    sorted_students = sorted(student_summaries, key=lambda s: s["total"], reverse=True)
    for rank_idx, s in enumerate(sorted_students, start=1):
        s["rank"] = rank_idx

    # 2. Column-Wise (Subject Performance)
    subject_summaries = []
    low_performing_subjects = []

    for j in range(num_subjects):
        col_scores = [marks_matrix[i][j] for i in range(num_students)]
        sub_total = sum(col_scores)
        sub_avg = sub_total / num_students
        sub_max = max(col_scores)
        sub_min = min(col_scores)

        # Subject topper
        topper_indices = [i for i in range(num_students) if marks_matrix[i][j] == sub_max]
        toppers = [student_names[i] for i in topper_indices]

        # Pass percentage
        pass_count = sum(1 for sc in col_scores if sc >= 40.0)
        pass_pct = (pass_count / num_students) * 100.0

        if sub_avg < 50.0:
            low_performing_subjects.append(subjects[j])

        subject_summaries.append({
            "subject": subjects[j],
            "average": sub_avg,
            "max": sub_max,
            "min": sub_min,
            "toppers": ", ".join(toppers),
            "pass_pct": pass_pct
        })

    class_topper = sorted_students[0]

    return {
        "student_summaries": student_summaries,
        "subject_summaries": subject_summaries,
        "class_topper": class_topper,
        "low_performing_subjects": low_performing_subjects
    }


def main():
    print("=" * 85)
    print("       DR. RVR & NRI INSTITUTE OF TECHNOLOGY - CSE DEPARTMENT")
    print("      CASE STUDY 09: STUDENT MARKS MATRIX & COHORT ANALYSIS")
    print("=" * 85)

    print("\n[INFO] Press Enter on prompt to load academic cohort marks matrix.\n")
    choice = input("Do you want to use default demonstration marks matrix? (y/n): ").strip().lower()

    if choice != 'n':
        students = ["Aarav", "Bhavna", "Chirag", "Deepika", "Eshwar", "Farhan"]
        subjects = ["Python", "DSA", "Maths", "Physics", "English"]
        # Matrix: 6 rows (students), 5 cols (subjects)
        marks_matrix = [
            [85, 90, 78, 82, 88],  # Aarav (Total: 423)
            [92, 95, 88, 91, 90],  # Bhavna (Total: 456 - Class Topper)
            [45, 52, 38, 48, 60],  # Chirag (Total: 243)
            [74, 80, 68, 72, 75],  # Deepika (Total: 369)
            [32, 40, 35, 38, 50],  # Eshwar (Total: 195)
            [68, 72, 60, 65, 70]   # Farhan (Total: 335)
        ]
    else:
        n_st = int(input("Enter number of students: "))
        n_sb = int(input("Enter number of subjects: "))
        subjects = []
        for j in range(n_sb):
            subjects.append(input(f"Enter Subject {j+1} Name: ").strip())
        students = []
        marks_matrix = []
        for i in range(n_st):
            s_name = input(f"\nStudent {i+1} Name: ").strip()
            students.append(s_name)
            print(f"Enter marks for {s_name} in {subjects}:")
            scores = [float(x) for x in input("Space separated marks (0-100): ").split()]
            marks_matrix.append(scores)

    report = analyze_marks_matrix(students, subjects, marks_matrix)

    print("\n" + "=" * 90)
    print(f"{'STUDENT MARKS MATRIX (ROW-WISE ACADEMIC PERFORMANCE)':^90}")
    print("=" * 90)
    header = f"{'Name':<12} | " + " | ".join(f"{sub[:7]:<7}" for sub in subjects) + f" | {'Total':<6} | {'%':<6} | {'Rank':<5} | {'Grade'}"
    print(header)
    print("-" * 90)

    for st in report["student_summaries"]:
        row_scores = " | ".join(f"{sc:<7.1f}" for sc in st["scores"])
        print(f"{st['name']:<12} | {row_scores} | {st['total']:<6.1f} | {st['percentage']:<5.1f}% | {st['rank']:<5} | {st['grade']}")

    print("-" * 90)
    print(f"OVERALL CLASS TOPPER : {report['class_topper']['name']} (Rank 1 - {report['class_topper']['percentage']:.2f}%)")

    print("\n" + "=" * 90)
    print(f"{'SUBJECT STATISTICS (COLUMN-WISE PERFORMANCE & BENCHMARKING)':^90}")
    print("=" * 90)
    print(f"{'Subject':<14} | {'Average':<8} | {'Highest':<8} | {'Lowest':<8} | {'Pass %':<8} | {'Subject Topper(s)'}")
    print("-" * 90)

    for sub in report["subject_summaries"]:
        print(f"{sub['subject']:<14} | {sub['average']:<8.2f} | {sub['max']:<8.1f} | {sub['min']:<8.1f} | {sub['pass_pct']:<7.1f}% | {sub['toppers']}")

    print("-" * 90)
    if report["low_performing_subjects"]:
        print(f"⚠️  FACULTY ACTION ALERT: Subjects with Class Average < 50%: {', '.join(report['low_performing_subjects'])}")
    else:
        print("✓ All subjects achieved a healthy cohort average above 50%.")
    print("=" * 90)
    print("                      END OF CASE STUDY 09 REPORT")
    print("=" * 90)


if __name__ == "__main__":
    main()
