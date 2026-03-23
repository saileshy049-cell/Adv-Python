# Mixed-type tuple
data = (5, "hello", 12, 8, "python", 20, 3.5)

print("Original Tuple:", data)

# 1. Convert tuple to list
data_list = list(data)

# 2. Remove integers less than 10 using list comprehension
filtered_list = [x for x in data_list if not (isinstance(x, int) and x < 10)]

# 3. Convert back to tuple
result_tuple = tuple(filtered_list)

print("Modified Tuple:", result_tuple)