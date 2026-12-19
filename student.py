from utils import read_number, get_appreciation

SUBJECTS = ["Math", "Physics", "English"]


def calculate_average(grades):
    return sum(grades.values()) / len(grades)


def add_student(students):
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    grades = {}
    for subject in SUBJECTS:
        grades[subject] = read_number(f"Grade in {subject} (0-20): ")

    average = calculate_average(grades)
    students.append({
        "name": name,
        "grades": grades,
        "average": round(average, 2),
        "appreciation": get_appreciation(average),
    })
    print(f"Student '{name}' added. Average: {average:.2f}")


def show_students(students):
    if not students:
        print("No students yet.")
        return
    print("\n{:<20} {:<10} {:<12}".format("Name", "Average", "Result"))
    print("-" * 42)
    for s in students:
        print("{:<20} {:<10} {:<12}".format(
            s["name"], s["average"], s["appreciation"]))


def find_student(students):
    name = input("Name to search: ").strip().lower()
    found = False
    for s in students:
        if name in s["name"].lower():
            found = True
            print(f"\n{s['name']} - Average: {s['average']} ({s['appreciation']})")
            for subject, grade in s["grades"].items():
                print(f"  {subject}: {grade}")
    if not found:
        print("Student not found.")


def delete_student(students):
    name = input("Name to delete: ").strip().lower()
    for s in students:
        if s["name"].lower() == name:
            students.remove(s)
            print(f"Student '{s['name']}' deleted.")
            return
    print("Student not found.")


def show_best_student(students):
    if not students:
        print("No students yet.")
        return
    best = max(students, key=lambda s: s["average"])
    print(f"Best student: {best['name']} with {best['average']}")