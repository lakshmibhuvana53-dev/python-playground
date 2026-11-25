print("Tables of numbers from 1 to 10")
number = int(input("Enter a number to print its table: "))
print(f"Table of {number}:")
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")