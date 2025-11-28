def calculate_grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "Fail"

while True:
    print("\n--- STUDENT GRADER ---")
    print("1. Enter Student Mark")
    print("2. Exit")

    choice = input("Choose: ")

    if choice == "1":
        try:
            mark = float(input("Enter mark (0–100): "))
            grade = calculate_grade(mark)
            print(f"You got {grade}")
        except:
            print("Please enter a valid number.")
    elif choice == "2":
        print(f"Exiting... Goodbye!")
        break
    else:
        print("Invalid option.")