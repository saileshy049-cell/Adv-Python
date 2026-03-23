# List of strings
strings = ["madam", "hello world", "python", "racecar", "data science"]

# 1. Sort strings by length
sorted_strings = sorted(strings, key=lambda x: len(x))
print("Sorted by length:", sorted_strings)

# 2. Identify palindromes
palindromes = [s for s in strings if s == s[::-1]]
print("Palindromes:", palindromes)

# 3. Replace spaces with hyphens
hyphen_strings = [s.replace(" ", "-") for s in strings]
print("Spaces replaced with hyphens:", hyphen_strings)