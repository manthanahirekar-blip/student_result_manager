student = {}
while True:
    print("-----Student Manager App-----")
    print("1. Add Student")
    print("2. View Students")
    print("3.Check Result ")
    print("4. Exit")

    choice = input("Enter your choice : ")
#Add student
    if(choice == "1"):
        name = input("Enter student name : ")
        marks = int(input("Enter student marks : "))
        student[name] = marks
        print(f"{name} Successfully Added")

#View student
    elif(choice == "2"):
        if not student:
            print("No student found")

        else:
            for name,marks in student.items():
                print(name ," : ", marks)

#Check result
    elif(choice == "3"):
        name = input("Enter student name : ")
        if name in student :
            marks = student[name]

            if (marks <= 40):
                print("Fail")
            else:
                print("PASS")

        else:
            print("Student NOT Found")

    elif(choice == "4"):
        print("Exiting.....")
        break
#Exit
    else:
        print("Invalid input")
