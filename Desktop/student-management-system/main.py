import json

FILE = "students.json"


def load_students():
    try:
        with open(FILE, "r") as file:
            return json.load(file)
    except:
        return []


def save_students(students):
    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    students = load_students()

    print("\nAdd New Student")

    name = input("Name: ")
    age = input("Age: ")
    course = input("Course: ")

    student = {
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)

    save_students(students)

    print("Student added successfully!")


def show_students():

    students = load_students()

    if not students:
        print("No students found")
        return


    print("\nStudents:")

    for index, student in enumerate(students, 1):

        print(
            f"{index}. "
            f"{student['name']} | "
            f"{student['age']} years | "
            f"{student['course']}"
        )


def delete_student():

    students = load_students()

    show_students()

    number = int(input("\nDelete student number: "))

    students.pop(number-1)

    save_students(students)

    print("Deleted!")


while True:

    print("""
=====================
 Student Manager
=====================

1. Add student
2. Show students
3. Delete student
4. Exit
""")

    choice = input("Choose: ")


    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        break

    else:
        print("Invalid choice")