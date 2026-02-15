import json
import os

# ---------------- Student Class ----------------
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name        # name is an attribute of Student
        self.grade = grade

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }

# ---------------- Student Manager Class ----------------
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                return [Student(**s) for s in data]
        return []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

    def list_students(self):
        if not self.students:
            print("No students found.")
            return
        print(f"{'ID':<10}{'Name':<20}{'Grade':<10}")
        print("-" * 40)
        for s in self.students:
            print(f"{s.student_id:<10}{s.name:<20}{s.grade:<10}")

    def add_student(self, student_id, name, grade):
        if any(s.student_id == student_id for s in self.students):
            print(f"Error: Student ID '{student_id}' already exists.")
            return
        self.students.append(Student(student_id, name, grade))
        self.save_students()
        print(f"Student '{name}' added successfully.")

    def update_student(self, student_id, name=None, grade=None):
        for s in self.students:
            if s.student_id == student_id:
                if name:   # only update if name is provided
                    s.name = name
                if grade:  # only update if grade is provided
                    s.grade = grade
                self.save_students()
                print(f"Student ID '{student_id}' updated successfully.")
                return
        print(f"Error: Student ID '{student_id}' not found.")

    def delete_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                self.save_students()
                print(f"Student ID '{student_id}' deleted successfully.")
                return
        print(f"Error: Student ID '{student_id}' not found.")


# ---------------- CLI Menu ----------------
def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. List Students")
        print("2. Add Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            manager.list_students()
        elif choice == "2":
            sid = input("Enter ID: ").strip()
            name = input("Enter Name: ").strip()   # <-- name is defined here
            grade = input("Enter Grade: ").strip()
            manager.add_student(sid, name, grade)
        elif choice == "3":
            sid = input("Enter ID to update: ").strip()
            name = input("Enter new Name (leave blank to skip): ").strip()
            grade = input("Enter new Grade (leave blank to skip): ").strip()
            manager.update_student(sid, name if name else None, grade if grade else None)
        elif choice == "4":
            sid = input("Enter ID to delete: ").strip()
            manager.delete_student(sid)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()