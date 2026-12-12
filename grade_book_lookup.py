# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Vishruth Gundkanahalli
# Date: September 21, 2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

gradebook = {"Emma": [92, 68, 88], "Carlos": [97, 90, 84], "Priya": [85, 91, 89]}


def print_stats(student, grades):
    avg = sum(grades) / len(grades)
    top = max(grades)
    above_avg_count = 0
    for g in grades:
        if g > avg:
            above_avg_count = above_avg_count + 1
    ranked_grades = sorted(grades, reverse=True)

    print(student + ":", grades)
    print(f"Average: {avg:.2f}")
    print("Highest:", top)
    print("Scores above average:", above_avg_count)
    print("Sorted (highest to lowest):", ranked_grades)


student = input("Enter a Name to check Student Grades: ").strip()

if student in gradebook:
    print_stats(student, gradebook[student])
else:
    print("Name Not Found")
    choice = input("Would you like to add a student? (Y/N): ")
    if choice.upper() == "Y":
        raw_grades = input("Add scores separated by commas: ")
        pieces = raw_grades.split(",")

        grades = []
        # This loop converts each comma-separated grade entry into an integer and appends it to the list
        for grade in pieces:
            grades.append(int(grade.strip()))

        gradebook[student] = grades
        print(student, "added!")
        print_stats(student, grades)
