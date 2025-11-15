vg_attendance(self) -> float:
        if not self.attendance:
            return 0.0
        rates = [sum(1 for r in recs if r)/len(recs)*100 for recs in self.attendance.values() if recs]
        return sum(rates) / len(rates) if rates else 0.0

    def calculate_performance(self) -> float:
        gpa = self._compute_gpa()
        avg_attendance = self._compute_avg_attendance()
        print(f"GPA: {gpa}, Attendance: {avg_attendance:.1f}%")
        if gpa >= 3.5 and avg_attendance >= 90:
            print("Excellent performance!")
        elif gpa < 2.0 or avg_attendance < 60:
            print("Warning: Poor performance")
        return gpa


class Course:
    def __init__(self, code: str, title: str, credit_hours: int, lecturer: 'Lecturer' = None):
        self.code = code
        self.title = title
        self.credit_hours = credit_hours
        self.lecturer = lecturer
        self.students: List[Student] = []

    def enroll_student(self, student: Student) -> None:
        if student not in self.students:
            self.students.append(student)
            student.register_course(self)
            print(f"{student.name} added to {self.title}")

    def submit_grades(self, grade: str) -> None:
        for student in self.students:
            student.grades[self.code] = grade
            print(f"Assigned grade {grade} to {student.name} for {self.code}")

    def display_details(self) -> None:
        lecturer_name = self.lecturer.name if self.lecturer else "TBA"
        print(f"{self.code}: {self.title}, Credits: {self.credit_hours}, Lecturer: {lecturer_name}")
        print("Enrolled students:")
        for s in self.students:
            print(f"  - {s.name}")


class Lecturer(Person):
    def __init__(self, staff_id: str, name: str, email: str, department: str):
        super().__init__(staff_id, name, email)
        self.role = "Lecturer"
        self.department = department
        self.courses: List[Course] = []

    def assign_course(self, course: Course) -> None:
        if course not in self.courses:
            self.courses.append(course)
            course.lecturer = self
            print(f"{self.name} assigned to {course.title}")

    def print_summary(self) -> None:
        print(f"Lecturer: {self.name} ({self.department})")
        for c in self.courses:
            print(f"  Teaching: {c.title} ({len(c.students)} students)")


class Registrar:
    def __init__(self):
        self.students: List[Student] = []
        self.courses: List[Course] = []
        self.lecturers: List[Lecturer] = []

    def add_student(self, student: Student) -> None:
        self.students.append(student)
        print(f"Added student {student.name}")

    def add_course(self, course: Course) -> None:
        self.courses.append(course)

    def add_lecturer(self, lecturer: Lecturer) -> None:
        self.lecturers.append(lecturer)

    def _report_courses(self) -> None:
        for course in self.courses:
            course.display_details()

    def _report_lecturers(self) -> None:
        for lecturer in self.lecturers:
            lecturer.print_summary()

    def _report_students(self) -> None:
        for student in self.students:
            student.calculate_performance()

    def full_report(self) -> None:
        print("\n" + "="*50)
        print("   FULL UNIVERSITY REPORT")
        print("="*50 + "\n")
        self._report_courses()
        print()
        self._report_lecturers()
        print()
        self._report_students()


def main() -> None:
    reg = Registrar()

    c1 = Course("CS101", "Intro to Programming", 3)
    c2 = Course("CS201", "Data Structures", 4)

    l1 = Lecturer("L001", "Dr. Smith", "smith@uni.com", "CS")
    reg.add_lecturer(l1)

    s1 = Student("S001", "Alice", "alice@uni.com")
    s2 = Student("S002", "Bob", "bob@uni.com")
    reg.add_student(s1)
    reg.add_student(s2)

    l1.assign_course(c1)
    c1.enroll_student(s1)
    c1.enroll_student(s2)

    c1.submit_grades("A")

    s1.attendance["CS101"] = [True, True, False, True]
    s2.attendance["CS101"] = [True, False, True, False]

    reg.add_course(c1)
    reg.add_course(c2)

    reg.full_report()


if __name__ == "__main__":
    main()