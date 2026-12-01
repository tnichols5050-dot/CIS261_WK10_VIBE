# Terrance Nichols
# CIS261
# WK10 VIBE Coding

import os
import sys

DATA_FILE = "student_grades.txt"


def calculate_average(test1, test2, test3):
    return round((test1 + test2 + test3) / 3, 2)


def calculate_letter_grade(average):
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


def load_records():
    students = []
    if not os.path.exists(DATA_FILE):
        return students
    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split("|")
                    if len(parts) == 7:
                        name, student_id, t1, t2, t3, avg, grade = parts
                        students.append({
                            "name": name,
                            "id": student_id,
                            "test1": float(t1),
                            "test2": float(t2),
                            "test3": float(t3),
                            "average": float(avg),
                            "grade": grade,
                        })
    except (IOError, ValueError) as e:
        print(f"Error loading student records: {e}")
    return students


def save_records(students):
    print("\nSaving records...")
    try:
        with open(DATA_FILE, "w") as file:
            for s in students:
                file.write(
                    f"{s['name']}|{s['id']}|{s['test1']:.2f}|{s['test2']:.2f}|"
                    f"{s['test3']:.2f}|{s['average']:.2f}|{s['grade']}\n"
                )
        print(f"Saved {len(students)} student record(s) to file.")
    except IOError as e:
        print(f"Error saving student records: {e}")


def get_valid_score(prompt_text):
    while True:
        try:
            score = float(input(prompt_text))
            if 0 <= score <= 100:
                return score
            print("Please enter a score between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric score.")


def add_new_student(students):
    print("\n" + "=" * 60)
    print("ADD NEW STUDENT")
    print("=" * 60)
    while True:
        name = input("Enter student name: ").strip()
        if not name:
            print("Student name cannot be empty.")
            continue
        student_id = input("Enter student ID: ").strip()
        test1 = get_valid_score("Enter Test 1 score: ")
        test2 = get_valid_score("Enter Test 2 score: ")
        test3 = get_valid_score("Enter Test 3 score: ")

        average = calculate_average(test1, test2, test3)
        grade = calculate_letter_grade(average)

        student = {
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": grade,
        }
        students.append(student)
        print(f"\nAdded student: {name} (ID: {student_id})")
        print(f"  Average: {average:.2f} | Grade: {grade}\n")

        another = input("Add another student? (y/n): ").strip().lower()
        if another != "y":
            break


def display_all_students(students):
    print("\n" + "=" * 76)
    print("ALL STUDENT RECORDS")
    print("=" * 76)
    if not students:
        print("No student records available.")
        return

    print(
        f"{'Name':<20} {'ID':<10} {'Test 1':<10} {'Test 2':<10} "
        f"{'Test 3':<10} {'Average':<10} {'Grade':<6}"
    )
    print("-" * 76)
    for s in students:
        print(
            f"{s['name']:<20} {s['id']:<10} {s['test1']:<10.2f} {s['test2']:<10.2f} "
            f"{s['test3']:<10.2f} {s['average']:<10.2f} {s['grade']:<6}"
        )
    print("=" * 76)
    print(f"Total students: {len(students)}")


def search_student_by_name(students):
    print("\n" + "=" * 60)
    print("SEARCH STUDENT")
    print("=" * 60)
    query = input("Enter student name to search: ").strip()
    matches = [s for s in students if query.lower() in s["name"].lower()]

    if matches:
        for s in matches:
            print("\nFound student:")
            print(f"  Name: {s['name']}")
            print(f"  ID: {s['id']}")
            print(f"  Test 1: {s['test1']:.2f}")
            print(f"  Test 2: {s['test2']:.2f}")
            print(f"  Test 3: {s['test3']:.2f}")
            print(f"  Average: {s['average']:.2f}")
            print(f"  Grade: {s['grade']}")
    else:
        print(f"No student found with name: {query}")


def view_class_statistics(students):
    print("\n" + "=" * 60)
    print("CLASS STATISTICS")
    print("=" * 60)
    if not students:
        print("No student records available to calculate statistics.")
        return

    class_avg = sum(s["average"] for s in students) / len(students)
    highest = max(students, key=lambda s: s["average"])
    lowest = min(students, key=lambda s: s["average"])

    print(f"Class Average: {class_avg:.2f}")
    print(f"Highest Average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest Average: {lowest['average']:.2f} ({lowest['name']})")

    grade_counts = {}
    for s in students:
        grade_counts[s["grade"]] = grade_counts.get(s["grade"], 0) + 1

    print("\nGrade Distribution:")
    for grade, count in grade_counts.items():
        print(f"  {grade}: {count} student(s)")


def get_menu_choice_with_esc():
    """Supports single-key ESC in standard terminals and falls back to input() in Jupyter/IDEs."""
    try:
        import termios
        import tty

        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
            if ch == "\x1b":
                print("^[")
                return "ESC"
            print(ch)
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    except Exception:
        choice = input().strip()
        if choice == "\x1b" or choice.upper() == "ESC":
            return "ESC"
        return choice


def main():
    students = load_records()
    print("\n" + "=" * 60)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("=" * 60)

    while True:
        print("\n" + "=" * 60)
        print("STUDENT GRADE CALCULATOR")
        print("=" * 60)
        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Search Student by Name")
        print("4. View Class Statistics")
        print("5. Save and Exit (or type ESC)")
        print("=" * 60)
        print("Select an option (1-5) or press/type ESC to exit: ", end="", flush=True)

        choice = get_menu_choice_with_esc()

        if choice == "1":
            add_new_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            search_student_by_name(students)
        elif choice == "4":
            view_class_statistics(students)
        elif choice in ("5", "ESC"):
            save_records(students)
            print("Thank you for using Student Grade Calculator!")
            break
        else:
            print("Invalid choice. Please enter 1-5 or ESC.")


if __name__ == "__main__":
    main()
