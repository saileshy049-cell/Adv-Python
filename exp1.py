# Take input
sentence = input("Enter a sentence: ")

# Count vowels & consonants
vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0

for ch in sentence:
    if ch.isalpha():
        if ch in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

# Reverse sentence
reversed_sentence = sentence[::-1]

# Replace spaces with underscores
replaced_sentence = sentence.replace(" ", "_")

# Capitalize each word
capitalized_sentence = sentence.title()

# Output
print("\nVowels:", vowel_count)
print("Consonants:", consonant_count)
print("Reversed:", reversed_sentence)
print("Spaces replaced:", replaced_sentence)
print("Capitalized:", capitalized_sentence)