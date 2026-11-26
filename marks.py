def analyse(marks):
    topper_name = None
    topper_mark = None
    total = 0
    below_50 = []

    if not marks:
        print("No students found.")
        return
    

    for name, mark in marks.items():
        total += mark

        if topper_mark is None or mark > topper_mark:
            topper_name = name
            topper_mark = mark

        if mark < 50:
            below_50.append(name)

    average = total / len(marks)

    print(f"Topper: {topper_name} ({topper_mark})")
    print(f"Class average: {average:.2f}")
    print(f"Below 50: {below_50}")


analyse({"Asha": 82, "Ravi": 45, "Meena": 91})