# Student Record Manager
students = []

# Function to add student records
def add_students():
    n = int(input("Enter number of students: "))
    
    for i in range(n):
        print(f"\nEnter details for Student {i+1}:")
        name = input("Name: ")
        roll = input("Roll Number: ")
        marks = float(input("Marks: "))
        
        student = {
            "name": name,
            "roll": roll,
            "marks": marks
        }
        
        students.append(student)

# Function to display all students
def display_students():
    if not students:
        print("No records found!")
        return
    
    print("\nAll Student Records:")
    for s in students:
        print(s)

# Function to filter pass/fail students
def filter_students():
    passing_marks = 40
    
    print("\nPassed Students:")
    for s in students:
        if s["marks"] >= passing_marks:
            print(s["name"], "-", s["marks"])
    
    print("\nFailed Students:")
    for s in students:
        if s["marks"] < passing_marks:
            print(s["name"], "-", s["marks"])

# Menu-driven system
while True:
    print("\n--- Student Record Manager ---")
    print("1. Add Students")
    print("2. Display Students")
    print("3. Show Pass/Fail")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_students()
    elif choice == '2':
        display_students()
    elif choice == '3':
        filter_students()
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice!")