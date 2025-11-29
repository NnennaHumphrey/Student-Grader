from grade_manager import GradeManager

def main():
    manager = GradeManager()

    print("Student Grade Manager System")
    print("=" * 50)

    while True:
        print("\n1. Add Student")
        print("2. Add Grade")
        print("3. View Student Report")
        print("4. View Class Statistics")
        print("5. List All Students")
        print("6. Exit")

        choice = input("\nEnter choice (1-6): ").strip()

        if choice == '1':
            student_id = input("Enter Student ID: ").strip()
            name = input("Enter Name: ").strip()
            email = input("Enter Email: ").strip()
            try:
                manager.add_student(student_id, name, email)
                print("Student added successfully.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '2':
            student_id = input("Enter Student ID: ").strip()
            subject = input("Enter Subject: ").strip()
            try:
                grade = float(input("Enter Grade (0-100): "))
                manager.add_grade_to_student(student_id, subject, grade)
                print("Grade added successfully.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '3':
            student_id = input("Enter Student ID: ").strip()
            print(manager.generate_report(student_id))

        elif choice == '4':
            subject = input("Enter Subject: ").strip()
            stats = manager.get_class_statistics(subject)
            if stats:
                print(f"\nClass Statistics for {subject}:")
                print(f"  Students: {stats['count']}")
                print(f"  Average: {stats['average']}")
                print(f"  Median: {stats['median']}")
                print(f"  Highest: {stats['highest']}")
                print(f"  Lowest: {stats['lowest']}")
            else:
                print("No data found for this subject.")

        elif choice == '5':
            if manager.students:
                print("\nAll Students:")
                for sid, student in manager.students.items():
                    avg = student.get_average()
                    print(f"  {sid}: {student.name} - Avg: {avg if avg else 'N/A'}")
            else:
                print("No students found.")

        elif choice == '6':
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
