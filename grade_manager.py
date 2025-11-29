import json
import os

from datetime import datetime
from statistics import mean, median
from student import Student


class GradeManager:
    """Manages multiple students and their grades"""

    def __init__(self, filename='students.json'):
        self.filename = filename
        self.students = {}
        self.load_data()

    def add_student(self, student_id, name, email):
        if student_id in self.students:
            raise ValueError(f"Student {student_id} already exists")

        self.students[student_id] = Student(student_id, name, email)
        self.save_data()
        return self.students[student_id]

    def remove_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            self.save_data()
            return True
        return False

    def get_student(self, student_id):
        return self.students.get(student_id)

    def add_grade_to_student(self, student_id, subject, grade):
        if student_id not in self.students:
            raise ValueError(f"Student {student_id} not found")

        self.students[student_id].add_grade(subject, grade)
        self.save_data()

    def generate_report(self, student_id):
        student = self.get_student(student_id)
        if not student:
            return "Student not found"

        report = "\n" + "=" * 50 + "\n"
        report += "STUDENT REPORT\n"
        report += "=" * 50 + "\n"
        report += f"Name: {student.name}\n"
        report += f"ID: {student.student_id}\n"
        report += f"Email: {student.email}\n"
        report += f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        report += "\nSubject               Average    Grade\n"
        report += "-" * 50 + "\n"

        for subject, grades in student.grades.items():
            avg = mean(grades)
            letter = student.get_letter_grade(avg)
            report += f"{subject:<20} {avg:<10.2f} {letter}\n"

        overall_avg = student.get_average()
        if overall_avg:
            report += f"\nOverall Average:      {overall_avg:<10.2f} "
            report += f"{student.get_letter_grade(overall_avg)}\n"

        report += "=" * 50 + "\n"
        return report

    def get_class_statistics(self, subject):
        all_grades = []
        for student in self.students.values():
            if subject in student.grades:
                all_grades.extend(student.grades[subject])

        if not all_grades:
            return None

        return {
            'subject': subject,
            'count': len(all_grades),
            'average': round(mean(all_grades), 2),
            'median': round(median(all_grades), 2),
            'highest': max(all_grades),
            'lowest': min(all_grades)
        }

    def save_data(self):
        data = {sid: student.to_dict() for sid, student in self.students.items()}
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=2)

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                data = json.load(f)
                self.students = {
                    sid: Student.from_dict(sdata)
                    for sid, sdata in data.items()
                }
