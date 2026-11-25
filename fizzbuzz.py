# for numbers in range(1, 51):
#     if numbers % 3 == 0 and numbers % 5 == 0:
#         print("FizzBuzz")
#     elif numbers % 3 == 0:
#         print("Fizz")
#     elif numbers % 5 == 0:
#         print("Buzz")
#     else:
#         print(numbers)

rules={3: "Fizz", 5: "Buzz", 7: "Zap"}
for number in range (1, 51):
    result="" 
    for divisor, word in rules.items():
        if number % divisor == 0:
            result += word
    if result == "":
        print(number)
    else:
        print(result)