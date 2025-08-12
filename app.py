import json
import os

class Student:
    _id_counter = 1

    def __init__(self, name):
        self.id = Student._id_counter
        Student._id_counter += 1
        self.name = name
        self.subjects = {}

    def add_subject(self, subject, score):
        if 0 <= score <= 100:
            self.subjects[subject] = score
        else:
            print("Score must be between 0 and 100.")

    def calculate_average(self):
        return sum(self.subjects.values()) / len(self.subjects) if self.subjects else 0

    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"

    def to_dict(self):
        return {"id": self.id, "name": self.name, "subjects": self.subjects}

    @classmethod
    def from_dict(cls, data):
        obj = cls(data["name"])
        obj.id = data["id"]
        obj.subjects = data["subjects"]
        return obj


class GradeManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = input("Enter student name: ")
        student = Student(name)
        while True:
            subject = input("Enter subject name (or 'done' to finish): ")
            if subject.lower() == 'done':
                break
            try:
                score = int(input(f"Enter score for {subject}: "))
                student.add_subject(subject, score)
            except ValueError:
                print("Invalid score. Please enter a number.")
        self.students.append(student)
        print(f"Student {student.name} (ID: {student.id}) added.")

    def update_scores(self):
        try:
            sid = int(input("Enter student ID: "))
            student = self.find_student(sid)
            if student:
                subject = input("Enter subject to add/update: ")
                score = int(input("Enter score: "))
                student.add_subject(subject, score)
                print("Score updated.")
            else:
                print("Student not found.")
        except ValueError:
            print("Invalid ID.")

    def view_report(self):
        try:
            sid = int(input("Enter student ID: "))
            student = self.find_student(sid)
            if student:
                print(f"\nReport for {student.name} (ID: {student.id})")
                for sub, score in student.subjects.items():
                    print(f"{sub}: {score}")
                print(f"Average: {student.calculate_average():.2f}")
                print(f"Grade: {student.get_grade()}\n")
            else:
                print("Student not found.")
        except ValueError:
            print("Invalid ID.")

    def delete_student(self):
        try:
            sid = int(input("Enter student ID: "))
            student = self.find_student(sid)
            if student:
                self.students.remove(student)
                print("Student deleted.")
            else:
                print("Student not found.")
        except ValueError:
            print("Invalid ID.")

    def save_to_file(self):
        with open("grades.json", "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)
        print("Data saved to grades.json.")

    def load_from_file(self):
        if os.path.exists("grades.json"):
            with open("grades.json", "r") as f:
                data = json.load(f)
                self.students = [Student.from_dict(s) for s in data]
                if self.students:
                    Student._id_counter = max(s.id for s in self.students) + 1
            print("Data loaded from grades.json.")
        else:
            print("No data file found.")

    def find_student(self, sid):
        return next((s for s in self.students if s.id == sid), None)


def main():
    manager = GradeManager()
    manager.load_from_file()

    while True:
        print("\n--- Student Report Card Manager ---")
        print("1. Add Student")
        print("2. Update Scores")
        print("3. View Report")
        print("4. Delete Student")
        print("5. Save Data")
        print("6. Load Data")
        print("7. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.update_scores()
        elif choice == "3":
            manager.view_report()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            manager.save_to_file()
        elif choice == "6":
            manager.load_from_file()
        elif choice == "7":
            manager.save_to_file()
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
