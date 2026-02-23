students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter student course: ")

    student = {
        "Name": name,
        "Age": age,
        "Course": course
    }

    students.append(student)
    print("✅ Student added successfully!\n")


def view_students():
    if len(students) == 0:
        print("⚠ No student records found.\n")
    else:
        print("\n--- Student Records ---")
        for index, s in enumerate(students, start=1):
            print(f"{index}. Name: {s['Name']}, Age: {s['Age']}, Course: {s['Course']}")
        print()


while True:
    print("===== Student Record System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again.\n")
