# Employee Attendance System
employees = {}

# Add employee
def add_employee():
    name = input("Enter employee name: ")
    employees[name] = "Present"
    print("Employee added successfully!")

# Remove employee
def remove_employee():
    name = input("Enter employee name to remove: ")
    if name in employees:
        del employees[name]
        print("Employee removed successfully!")
    else:
        print("Employee not found!")

# Display employees
def display_employees():
    if employees:
        print("\nEmployee List:")
        for name, status in employees.items():
            print(name, "-", status)
    else:
        print("No employees found.")

# Menu-driven loop
while True:
    print("\n--- Employee Attendance System ---")
    print("1. Add Employee")
    print("2. Remove Employee")
    print("3. Display Employees")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_employee()
    elif choice == '2':
        remove_employee()
    elif choice == '3':
        display_employees()
    elif choice == '4':
        print("Exiting system...")
        break
    else:
        print("Invalid choice! Try again.")