from statistics import mean

class Student:
    """Represents a student with their grades"""

    def __init__(self, student_id, name, email):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.grades = {}  # {subject: [grades]}

    def add_grade(self, subject, grade):
        """Add a grade for a subject"""
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100")

        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

    def get_average(self, subject=None):
        """Get average grade for a subject or overall"""
        if subject:
            if subject in self.grades and self.grades[subject]:
                return round(mean(self.grades[subject]), 2)
            return None

        all_grades = [g for grades in self.grades.values() for g in grades]
        return round(mean(all_grades), 2) if all_grades else None

    def get_letter_grade(self, average):
        """Convert numerical grade to letter grade"""
        if average >= 90:
            return 'A'
        elif average >= 80:
            return 'B'
        elif average >= 70:
            return 'C'
        elif average >= 60:
            return 'D'
        else:
            return 'F'

    def to_dict(self):
        """Convert student object to dictionary for JSON"""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'email': self.email,
            'grades': self.grades
        }

    @classmethod
    def from_dict(cls, data):
        """Create student object from dictionary"""
        student = cls(data['student_id'], data['name'], data['email'])
        student.grades = data['grades']
        return student
