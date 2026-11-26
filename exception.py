def safe_int(prompt):
    while True:
        text = input(prompt)
        try:
            number = int(text)
            return number
        except ValueError:
            print("Please enter a whole number.")


age = safe_int("Enter your age: ")
print(f"You are {age} years old.")