# Student Record System
students = {}

# Function to add student
def add_student(name, marks):
    students[name] = {
        "marks": marks
    }

# Function to update marks
def update_marks(name, marks):
    if name in students:
        students[name]["marks"] = marks
    else:
        print("Student not found!")

# Function to compute average
def compute_average(name):
    if name in students:
        avg = sum(students[name]["marks"]) / len(students[name]["marks"])
        return avg
    else:
        return None

# Function to find topper
def find_topper():
    topper = None
    highest_avg = 0

    for name in students:
        avg = compute_average(name)
        if avg > highest_avg:
            highest_avg = avg
            topper = name

    return topper, highest_avg


# --------- Testing ---------
# Add students
add_student("Sailesh", [85, 90, 88])
add_student("Rahul", [78, 82, 80])
add_student("Priya", [92, 95, 94])

print("All Students:", students)

# Update marks
update_marks("Rahul", [80, 85, 83])

# Compute averages
print("\nAverages:")
for name in students:
    print(name, ":", compute_average(name))

# Find topper
topper, avg = find_topper()
print("\nTopper:", topper, "with average", avg)