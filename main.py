from storage import load_students, save_students
from student import (add_student, show_students, find_student,
                     delete_student, show_best_student)


def main():
    students = load_students()

    while True:
        print("\n=== Student Grades Manager ===")
        print("1) Add a student")
        print("2) Show all students")
        print("3) Search for a student")
        print("4) Delete a student")
        print("5) Show the best student")
        print("6) Save and exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
            save_students(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            find_student(students)
        elif choice == "4":
            delete_student(students)
            save_students(students)
        elif choice == "5":
            show_best_student(students)
        elif choice == "6":
            save_students(students)
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()