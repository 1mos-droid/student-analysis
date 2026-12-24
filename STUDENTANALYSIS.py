# Full name: <your full name>
# Index number: <your index number>
#
# STUDENTANALYSIS.py
# Student performance analysis program.
#
# The program:
#   1. Accepts the names and scores (Mathematics, English, Science) of at
#      least 5 students.
#   2. Stores the data in a list of dictionaries (one dictionary per student).
#   3. Calculates each student's total, average and grade.
#   4. Displays a formatted report with a performance status for each student.
#   5. Shows the students with the highest and lowest averages, and the
#      subjects with the highest and lowest averages across all students.
#
# Grades (based on the student's average):
#   A: 90 - 100,  B: 80 - 89,  C: 70 - 79,  D: 60 - 69,  F: below 60
#
# Performance status (the question does not give the ranges, so it is
# linked to the grade like this):
#   A          -> Excellent
#   B          -> Good
#   C or D     -> Average
#   F          -> Poor

SUBJECTS = ["Mathematics", "English", "Science"]
MIN_STUDENTS = 5


def get_name(prompt):
    """Ask for a name until a non-empty one is entered."""
    while True:
        name = input(prompt).strip()
        if name != "":
            return name
        print("  Name cannot be empty. Please try again.")


def get_score(prompt):
    """Ask for a score until a number from 0 to 100 is entered."""
    while True:
        text = input(prompt).strip()
        try:
            score = float(text)
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 <= score <= 100:
            return score
        print("  Score must be between 0 and 100.")


def get_number_of_students():
    """Ask how many students to enter (at least MIN_STUDENTS)."""
    while True:
        text = input("How many students do you want to enter? (at least "
                     + str(MIN_STUDENTS) + "): ").strip()
        if text.isdigit() and int(text) >= MIN_STUDENTS:
            return int(text)
        print("  Please enter a whole number of at least " + str(MIN_STUDENTS) + ".")


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def performance_status(grade):
    """Return the performance status for a grade."""
    if grade == "A":
        return "Excellent"
    elif grade == "B":
        return "Good"
    elif grade == "C" or grade == "D":
        return "Average"
    else:
        return "Poor"


def format_score(score):
    """Show whole numbers without '.0' (e.g. 85 instead of 85.0)."""
    if score == int(score):
        return str(int(score))
    return str(round(score, 2))


# ---------------------------------------------------------------
# i) Accept input  and  ii) store it in a list of dictionaries
# ---------------------------------------------------------------
def collect_students():
    students = []
    count = get_number_of_students()

    for number in range(1, count + 1):
        print("\nStudent " + str(number))
        student = {"name": get_name("  Name: "), "scores": {}}
        for subject in SUBJECTS:
            student["scores"][subject] = get_score("  " + subject + " score: ")
        students.append(student)

    return students


# ---------------------------------------------------------------
# iii) Calculate total, average and grade for each student
# ---------------------------------------------------------------
def calculate_statistics(students):
    for student in students:
        total = 0
        for subject in SUBJECTS:
            total = total + student["scores"][subject]
        average = total / len(SUBJECTS)

        student["total"] = total
        student["average"] = average
        student["grade"] = calculate_grade(average)
        student["status"] = performance_status(student["grade"])


# ---------------------------------------------------------------
# iv) Display a formatted report
# ---------------------------------------------------------------
def display_report(students):
    line = "-" * 92
    print("\n" + "STUDENT PERFORMANCE REPORT".center(92))
    print(line)
    print("{:<20}{:>12}{:>9}{:>9}{:>9}{:>10}{:>7}  {:<12}".format(
        "Name", "Mathematics", "English", "Science",
        "Total", "Average", "Grade", "Status"))
    print(line)

    for student in students:
        scores = student["scores"]
        print("{:<20}{:>12}{:>9}{:>9}{:>9}{:>10.2f}{:>7}  {:<12}".format(
            student["name"][:19],
            format_score(scores["Mathematics"]),
            format_score(scores["English"]),
            format_score(scores["Science"]),
            format_score(student["total"]),
            student["average"],
            student["grade"],
            student["status"]))

    print(line)


# ---------------------------------------------------------------
# v) Highest / lowest student and subject averages
# ---------------------------------------------------------------
def display_summary(students):
    # Highest and lowest student averages.
    # (If two or more students share the top or bottom average,
    #  all of their names are shown.)
    highest = students[0]["average"]
    lowest = students[0]["average"]
    for student in students:
        if student["average"] > highest:
            highest = student["average"]
        if student["average"] < lowest:
            lowest = student["average"]

    top_students = [s["name"] for s in students if s["average"] == highest]
    bottom_students = [s["name"] for s in students if s["average"] == lowest]

    # Average score for each subject across all students.
    subject_averages = {}
    for subject in SUBJECTS:
        total = 0
        for student in students:
            total = total + student["scores"][subject]
        subject_averages[subject] = total / len(students)

    best_value = max(subject_averages.values())
    worst_value = min(subject_averages.values())
    best_subjects = [s for s in SUBJECTS if subject_averages[s] == best_value]
    worst_subjects = [s for s in SUBJECTS if subject_averages[s] == worst_value]

    print("\nSUBJECT AVERAGES (all students)")
    for subject in SUBJECTS:
        print("  {:<12} {:.2f}".format(subject, subject_averages[subject]))

    print("\nSUMMARY")
    print("  Student with the highest average: {} ({:.2f})".format(
        ", ".join(top_students), highest))
    print("  Student with the lowest average:  {} ({:.2f})".format(
        ", ".join(bottom_students), lowest))
    print("  Subject with the highest average: {} ({:.2f})".format(
        ", ".join(best_subjects), best_value))
    print("  Subject with the lowest average:  {} ({:.2f})".format(
        ", ".join(worst_subjects), worst_value))


def main():
    print("=== Student Performance Analysis ===")
    students = collect_students()
    calculate_statistics(students)
    display_report(students)
    display_summary(students)


main()
