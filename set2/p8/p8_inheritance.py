# Name: VILA, KEVIN V.
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism
# Date: December 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print("\n===== STUDENT INFORMATION =====")
        print(f"Hello! My name is {self.name}.")
        print(f"Age: {self.age}")
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")


class Teacher(Person):
    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    def introduce(self):
        print("\n===== TEACHER INFORMATION =====")
        print(f"Hello! My name is {self.name}.")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")
        print(f"Department: {self.department}")


def main():
    person1 = Student("Kevin Vila", 21, "23-LN-5157", "Information Technology")
    person2 = Teacher("John Jhoronjon", 38, "Programming", "IT Department")
    person3 = Student("Mark Lang", 22, "23-LN-1234", "Information Technology")

    people = [person1, person2, person3]

    print("===== PERSON INTRODUCTIONS =====")
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()
