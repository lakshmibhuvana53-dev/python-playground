def check_even_odd():
    while True:
        text=input("Enter a number (or quit): ")
        if text.lower() == "quit":
            print("Goodbye!")
            break
        try:
            number = int(text)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        
        if number == 0:
            print("0 is zero")
        elif number > 0:
            print(f"{number} is a positive number.")
        else:
            print(f"{number} is a negative number.")
        
        if number % 2 == 0:
            print(f"{number} is an even number.")
        else:
            print(f"{number} is an odd number.")

check_even_odd()