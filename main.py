print("Welcome to Student Management System")
students = []
def contact():
    print("Contact: student@example.com")

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    student = {
        "name": name,
        "roll": roll
    }

    students.append(student)
    print("Student added successfully!")

def show_students():
    if not students:
        print("No students found.")
        return

    for student in students:
        print("Name:", student["name"])
        print("Roll:", student["roll"])
        print("----------------")
def search_student():
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("Student found!")
            print(student)
            return

    print("Student not found")
while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Exit")
    print("4. Search Student")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        break
    elif choice == "4":
    search_student()    
    else:
        print("Invalid choice")

