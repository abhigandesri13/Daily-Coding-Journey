# Integrated mini project

''' Student Result Management System

Your program should:
1. Allow the user to add a student's name and marks.
2. Search for a particular student.
3. Display all student records.
4. Calculate the average marks.
5. Find the highest-scoring student.
6. Display the number of students who passed and failed.
7. Exit the program.

Rules:
- Store student records using a dictionary.
- Use loops and conditional statements.
- Validate marks between 0 and 100.
- Use 40 as the passing mark.
- Handle an empty student database.
- Prevent blank student names.

Example data:
students = { "Abhi": 85,    "Rahul": 65,    "Kiran": 35,    "Ajay": 90 }

Expected calculations:
Average marks: 68.75
Highest scorer: Ajay - 90
Passed students: 3
Failed students: 1
Total students: 4 '''

student_record = {}

while True:
    print("\nStudent Result Management System")
    print("1. Add student record")
    print("2. Search for a student")
    print("3. Display all records")
    print("4. Calculate average marks")
    print("5. Find highest scorer")
    print("6. Count passed and failed students")
    print("7. Exit")

    try:
        option = int(input("Choose an option (1-7): "))
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 7.")
        continue

    if option == 1:

        while True:
            name = input("Enter student name: ").strip()

            if len(name) == 0:
                print("Invalid name. Please try again.")
            else:
                break

        while True:
            try:
                marks = int(input("Enter marks (0-100): "))

                if 0 <= marks <= 100:
                    break

                print("Invalid marks. Please enter a number between 0 and 100.")

            except ValueError:
                print("Invalid input. Please enter a number.")

        student_record[name] = marks

    elif option == 2:

        name = input("Enter student name to search: ").strip()

        if name in student_record:
            print(f"{name} : {student_record[name]}")
        else:
            print("Student not found.")

    elif option == 3:

        if len(student_record) != 0:

            for name, marks in student_record.items():
                print(f"{name} : {marks}")

        else:
            print("No records available.")

    elif option == 4:

        if len(student_record) != 0:

            total = 0

            for marks in student_record.values():
                total += marks

            average = total / len(student_record)

            print("Average marks:", average)

        else:
            print("No records available.")

    elif option == 5:

        if len(student_record) != 0:

            highest_name = max(student_record, key=student_record.get)
            highest = student_record[highest_name]

            print("Highest scorer:", highest_name, "with marks:", highest)

        else:
            print("No records available.")

    elif option == 6:

        if len(student_record) != 0:

            pass_stu = 0
            fail_stu = 0

            for marks in student_record.values():

                if marks >= 40:
                    pass_stu += 1
                else:
                    fail_stu += 1

            print("Number of students who passed:", pass_stu)
            print("Number of students who failed:", fail_stu)

        else:
            print("No records available.")

    elif option == 7:

        print("Exiting the program.")
        break

    else:

        print("Invalid option. Please choose a number between 1 and 7.")