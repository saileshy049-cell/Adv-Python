# Take two integers as input
num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))

# Arithmetic operations
sum_result = num1 + num2
difference = num1 - num2
product = num1 * num2

# Handle division safely
if num2 != 0:
    division = num1 / num2
else:
    division = "Undefined (division by zero)"

# Even/Odd check
def check_even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

num1_type = check_even_odd(num1)
num2_type = check_even_odd(num2)

# Convert one number to float
num1_float = float(num1)

# Output results
print("\nResults:")
print("Sum:", sum_result)
print("Difference:", difference)
print("Product:", product)
print("Division:", division)

print("\nEven/Odd Check:")
print(f"{num1} is {num1_type}")
print(f"{num2} is {num2_type}")

print("\nFloat Conversion:")
print(f"{num1} as float:", num1_float)