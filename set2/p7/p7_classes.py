# Name: VILA, KEVIN V.
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes
# Date: December 2026


class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.subject_code} - {self.subject_name}")


class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
            return True
        print("Invalid grade! Grade must be from 0 to 100.")
        return False

    def update_information(self, name, course):
        self.name = name
        self.course = course

    def display_information(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.get_grade()}")
        print("---------------------------")


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_section(self):
        print("\n===== SECTION INFORMATION =====")
        print(f"Section: {self.section_name}")
        print("Subject:")
        self.subject.display_subject()
        print("\n===== STUDENT LIST =====")
        for student in self.students:
            student.display_information()


def main():
    subject = Subject("IT101", "Introduction to Programming")
    section = Section("IV-BSIT C", subject)

    student1 = Student("2026-001", "Kevin Vila", "BSIT", 90)
    student2 = Student("2026-002", "Aaron Legayo", "BSIT", 88)
    student3 = Student("2026-003", "James Cabaluna", "BSIT", 92)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("Updating the first student's information...")
    student1.update_information("Kevin V. Vila", "BSIT IV-B")
    student1.set_grade(95)

    print("\nAttempting to enter an invalid grade...")
    student2.set_grade(120)

    section.display_section()


if __name__ == "__main__":
    main()
