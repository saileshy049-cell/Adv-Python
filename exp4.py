# Create a student marks dictionary
student_marks = {
    "Sailesh": 85,
    "Rahul": 78,
    "Priya": 92
}

# Display original dictionary
print("Original Dictionary:", student_marks)

# 1. Add a new student
student_marks["Amit"] = 88
print("\nAfter Adding Amit:", student_marks)

# 2. Update marks of a student
student_marks["Rahul"] = 82
print("\nAfter Updating Rahul's Marks:", student_marks)

# 3. Delete a student entry
del student_marks["Priya"]
print("\nAfter Deleting Priya:", student_marks)

# 4. Display keys, values, and items
print("\nKeys:", student_marks.keys())
print("Values:", student_marks.values())
print("Items:", student_marks.items())