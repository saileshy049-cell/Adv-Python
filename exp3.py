# Original mixed-type tuple
mixed_tuple = (10, "hello", 3.5, True, "world", 7)

# 1. Filter numeric values (int and float)
numeric_values = tuple(x for x in mixed_tuple if isinstance(x, (int, float)))

print("Original Tuple:", mixed_tuple)
print("Numeric Values:", numeric_values)


# 2. Attempt to modify tuple (will raise error)
try:
    mixed_tuple[0] = 100
except TypeError as e:
    print("Error while modifying tuple:", e)


# 3. Concatenate two tuples
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

concatenated_tuple = tuple1 + tuple2

print("Tuple 1:", tuple1)
print("Tuple 2:", tuple2)
print("Concatenated Tuple:", concatenated_tuple)