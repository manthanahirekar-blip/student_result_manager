student = {}

try:
    with open("students.txt", "r") as file:
        for line in file:
            name, marks = line.strip().split(",")
            student[name] = int(marks)

except FileNotFoundError:
    print("No previous records found. Starting fresh.")

while True:
    print("\n-----Student Manager App-----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add student
    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter student marks: "))

        student[name] = marks

        # Save all records into file
        with open("students.txt", "w") as file:
            for name, marks in student.items():
                file.write(f"{name},{marks}\n")

        print(f"{name} Successfully Added")

    # View students
    elif choice == "2":
        if not student:
            print("No student found")

        else:
            for name, marks in student.items():
                print(name, ":", marks)

    # Check result
    elif choice == "3":
        name = input("Enter student name: ")

        if name in student:
            marks = student[name]

            if marks <= 40:
                print("Fail")
            else:
                print("PASS")

        else:
            print("Student NOT Found")

    # Exit
    elif choice == "4":
        print("Exiting.....")
        break

    else:
        print("Invalid input")
