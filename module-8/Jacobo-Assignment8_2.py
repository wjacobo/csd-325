
# Name: Walter Jacobo
# Date: November 2026
# Assignment: CSD325 Module 8.2 - JSON Practice
# Purpose: Read, display, update, and save a student JSON file.

import json


def print_students(student_list):
    """Display the names, IDs, and emails of all students."""
    for student in student_list:
        print(
            f"{student['L_Name']}, {student['F_Name']} : "
            f"ID = {student['Student_ID']} , "
            f"Email = {student['Email']}"
        )


def main():
    """Read the student list, add a student, and save the changes."""

    # Read the existing student records from the JSON file.
    with open("Student.json", "r", encoding="utf-8") as file:
        students = json.load(file)

    # Display the original student list.
    print("Original Student List:")
    print_students(students)

    # Create a new student record using the same JSON fields.
    new_student = {
        "F_Name": "Walter",
        "L_Name": "Jacobo",
        "Student_ID": 78901,
        "Email": "wjacobo@example.com"
    }

    # Add the student if the record does not already exist.
    if not any(
        student["Student_ID"] == new_student["Student_ID"]
        for student in students
    ):
        students.append(new_student)

    # Display the updated student list.
    print("\nUpdated Student List:")
    print_students(students)

    # Save the updated list as valid JSON.
    with open("Student.json", "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

    print("\nStudent.json file was successfully updated.")


if __name__ == "__main__":
    main()
