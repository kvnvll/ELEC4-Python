# Name: VILA, KEVIN V.
# Section: IV-BSIT C
# Activity: P5 - Student Information File System
# Date: December 2026

FILE_NAME = "set2/p5/students.txt"


def load_students():
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 4:
                    try:
                        students.append({
                            "id": parts[0],
                            "name": parts[1],
                            "course": parts[2],
                            "average": float(parts[3])
                        })
                    except ValueError:
                        print("Skipping a record with an invalid average.")
    except FileNotFoundError:
        print("No existing student file found. Starting with empty records.")
    return students


def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


def add_student(students):
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Student ID is required.")
        return
    if any(student["id"] == student_id for student in students):
        print("Student ID already exists!")
        return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()
    if not name or not course or any("|" in value for value in (student_id, name, course)):
        print("All fields are required. The | character is not allowed.")
        return

    try:
        average = float(input("Enter General Average: "))
        if not 0 <= average <= 100:
            print("Average must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid average. Please enter a number.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    })
    save_students(students)
    print("Student record successfully saved!")


def display_students(students):
    if not students:
        print("No student records available.")
        return

    print("\n===== STUDENT RECORDS =====")
    for student in students:
        print(f"Student ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Course/Section: {student['course']}")
        print(f"General Average: {student['average']}")
        print("---------------------------")


def search_student(students):
    student_id = input("Enter Student ID to search: ").strip()
    for student in students:
        if student["id"] == student_id:
            print("\n===== STUDENT FOUND =====")
            print(f"Student ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Course/Section: {student['course']}")
            print(f"General Average: {student['average']}")
            return
    print("Student not found!")


def update_student(students):
    student_id = input("Enter Student ID to update: ").strip()
    for student in students:
        if student["id"] == student_id:
            print("Leave a field blank to keep its current value.")
            name = input("New Full Name: ").strip()
            course = input("New Course/Section: ").strip()
            average_input = input("New General Average: ").strip()

            if name:
                if "|" in name:
                    print("The | character is not allowed.")
                    return
                student["name"] = name

            if course:
                if "|" in course:
                    print("The | character is not allowed.")
                    return
                student["course"] = course

            if average_input:
                try:
                    average = float(average_input)
                    if not 0 <= average <= 100:
                        print("Average must be between 0 and 100.")
                        return
                    student["average"] = average
                except ValueError:
                    print("Invalid average.")
                    return

            save_students(students)
            print("Student information successfully updated!")
            return
    print("Student not found!")


def main():
    students = load_students()
    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Program closed. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
