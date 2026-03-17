class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def __str__(self):
        return f"ID: {self.id} | Name: {self.name} | Grade: {self.grade}"


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student added.")

    def view_students(self):
        if not self.students:
            print("No students found.")
        else:
            print("--- Student List ---")
            for s in self.students:
                print(s)

    def update_grade(self, student_id, new_grade):
        for s in self.students:
            if s.id == student_id:
                s.grade = new_grade
                print("Grade updated.")
                return
        print("Student not found.")


def main():
    manager = StudentManager()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Grade")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            manager.add_student(Student(sid, name, grade))

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            sid = input("Enter ID: ")
            new_grade = input("Enter new grade: ")
            manager.update_grade(sid, new_grade)

        elif choice == "4":
            print("Goodbye")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()