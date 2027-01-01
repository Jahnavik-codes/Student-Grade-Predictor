def add_student():

    print("\n--- ADD STUDENT ---")

    name = input("Enter student name: ")

    while True:
        try:
            marks = []

            for i in range(1, 6):
                mark = int(input(f"Enter subject {i} marks: "))

                if mark < 0 or mark > 100:
                    print("Invalid marks! Enter between 0 and 100.")
                    break

                marks.append(mark)

            if len(marks) == 5:
                break

        except ValueError:
            print("Please enter numbers only.")

    total = sum(marks)
    average = total / 5

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("\n--- STUDENT RESULTS ---")
    print("Name:", name)
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)

    with open("student_results.txt", "a") as file:
        file.write(f"\nName: {name}")
        file.write(f"\nTotal: {total}")
        file.write(f"\nAverage: {average}")
        file.write(f"\nGrade: {grade}")
        file.write("\n-------------------")

    print("Student record saved!")


def view_records():

    print("\n--- SAVED STUDENT RECORDS ---")

    try:
        with open("student_results.txt", "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("No student records found.")


while True:

    print("\n===== STUDENT GRADE PREDICTOR =====")
    print("1. Add Student")
    print("2. View Student Records")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_records()

    elif choice == "3":
        print("Thank you for using Student Grade Predictor!")
        break

    else:
        print("Invalid choice! Please try again.")