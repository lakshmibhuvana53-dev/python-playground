def calculate(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    else:
        raise ValueError(f"Unknown operator: {operator}")


# print(calculate(6, 3, "+"))   
# print(calculate(6, 3, "*"))  

for a, b, op in [(6, 0, "/"), (6, 3, "%"), (6, 3, "/")]:
    try:
        print(calculate(a, b, op))
    except ValueError as e:
        print("Error:", e)