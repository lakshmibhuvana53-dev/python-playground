def get_grades(marks):
    grades = []

    for mark in marks:
        if mark >= 75:
            grades.append("A")
        elif mark >= 60:
            grades.append("B")
        elif mark >= 50:
            grades.append("C")
        else:
            grades.append("Fail")

    return grades


print(get_grades([75, 74, 60, 59, 50, 49]))   