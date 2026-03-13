students = {}

while True:
    print("\n*** Student Management System***")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Calculate Average")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        roll = input("Enter Roll Number: ")

        if roll in students:
            print("Student already exists!")
        else:
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            marks = list(map(int, input("Enter marks (space separated): ").split()))

            students[roll] = {
                "name": name,
                "age": age,
                "marks": marks
            }

            print("Student added successfully!")

    # View Students
    elif choice == "2":
        if not students:
            print("No students found")
        else:
            for roll, details in students.items():
                print("\nRoll No:", roll)
                print("Name:", details["name"])
                print("Age:", details["age"])
                print("Marks:", details["marks"])
                print("-" * 20)

    # Search Student
    elif choice == "3":
        roll = input("Enter Roll to search: ")

        if roll in students:
            details = students[roll]
            print("Name:", details["name"])
            print("Age:", details["age"])
            print("Marks:", details["marks"])
        else:
            print("Student not found")

    # Delete Student
    elif choice == "4":
        roll = input("Enter Roll to delete: ")

        if roll in students:
            del students[roll]
            print("Student details deleted ")
        else:
            print("Student not found!")

    # Calculate Average
    elif choice == "5":
        roll = input("Enter Roll : ")

        if roll in students:
            marks = students[roll]["marks"]
            average = sum(marks) / len(marks)
            print("Average Marks:", average)
        else:
            print("Student not found!")

    # Exit
    elif choice == "6":
        print("Exiting program")
        break

    else:
        print("Invalid choice please Try again!.")
