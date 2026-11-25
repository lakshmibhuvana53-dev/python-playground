sentence = input("Enter a sentence: ").lower()
count = 0
for char in sentence:
    if char in "aeiou":
        count += 1
        print(f"{char} is a vowel.")
print(f"Total vowels in the string: {count}")