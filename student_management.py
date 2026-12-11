class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}

    def add_grade(self, course_code, score):
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise ValueError("Score must be a number between 0 and 100.")
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")
        self._grades[course_code] = float(score)

    def get_average(self):
        if not self._grades:
            return 0.0
        return sum(self._grades.values()) / len(self._grades)

    def __repr__(self):
        return f"ID: {self.student_id} | {self.name} | GPA Avg: {self.get_average():.1f}%"


class Course:
    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title
        self.enrolled_students = []

    def enroll_student(self, student):
        if any(s.student_id == student.student_id for s in self.enrolled_students):
            return False
        self.enrolled_students.append(student)
        return True

    def get_class_average(self):
        scores = [
            student._grades[self.course_code]
            for student in self.enrolled_students
            if self.course_code in student._grades
        ]
        if not scores:
            return 0.0
        return sum(scores) / len(scores)


class StudentManager:
    def __init__(self):
        self.students = {}
        self.courses = {}

    def add_student(self, student_id, name):
        if student_id in self.students:
            raise ValueError(f"Student ID '{student_id}' already exists.")
        student = Student(student_id, name)
        self.students[student_id] = student
        return student

    def create_course(self, course_code, title):
        if course_code in self.courses:
            raise ValueError(f"Course code '{course_code}' already exists.")
        course = Course(course_code, title)
        self.courses[course_code] = course
        return course

    def enroll_student_in_course(self, student_id, course_code):
        if student_id not in self.students:
            raise KeyError(f"Student '{student_id}' not found.")
        if course_code not in self.courses:
            raise KeyError(f"Course '{course_code}' not found.")
        return self.courses[course_code].enroll_student(self.students[student_id])

    def record_grade(self, student_id, course_code, score):
        if student_id not in self.students:
            raise KeyError(f"Student '{student_id}' not found.")
        if course_code not in self.courses:
            raise KeyError(f"Course '{course_code}' not found.")
        student = self.students[student_id]
        if not any(s.student_id == student_id for s in self.courses[course_code].enrolled_students):
            self.courses[course_code].enroll_student(student)
        student.add_grade(course_code, score)

    def get_top_student(self):
        if not self.students:
            return None
        return max(self.students.values(), key=lambda s: s.get_average())


def run_cli():
    manager = StudentManager()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student")
        print("2. Create Course")
        print("3. Enroll Student in Course")
        print("4. Record Grade")
        print("5. View All Students")
        print("6. View Course Average")
        print("7. View Highest-Performing Student")
        print("8. Exit")

        choice = input("Choose an option (1-8): ").strip()

        try:
            if choice == "1":
                sid = input("Student ID: ").strip()
                name = input("Student Name: ").strip()
                student = manager.add_student(sid, name)
                print("Added:", student)
            elif choice == "2":
                code = input("Course Code: ").strip()
                title = input("Course Title: ").strip()
                course = manager.create_course(code, title)
                print(f"Created course {course.course_code}: {course.title}")
            elif choice == "3":
                sid = input("Student ID: ").strip()
                code = input("Course Code: ").strip()
                enrolled = manager.enroll_student_in_course(sid, code)
                print("Enrolled." if enrolled else "Student already enrolled in course.")
            elif choice == "4":
                sid = input("Student ID: ").strip()
                code = input("Course Code: ").strip()
                score = float(input("Score (0-100): ").strip())
                manager.record_grade(sid, code, score)
                print("Grade recorded.")
            elif choice == "5":
                for student in manager.students.values():
                    print(student)
            elif choice == "6":
                code = input("Course Code: ").strip()
                if code not in manager.courses:
                    print("Course not found.")
                else:
                    avg = manager.courses[code].get_class_average()
                    print(f"Class average for {code}: {avg:.1f}%")
            elif choice == "7":
                top = manager.get_top_student()
                print("Top student:", top if top else "No students recorded.")
            elif choice == "8":
                print("Exiting Student Management System.")
                break
            else:
                print("Invalid choice. Enter a number from 1 to 8.")
        except (ValueError, KeyError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    run_cli()
