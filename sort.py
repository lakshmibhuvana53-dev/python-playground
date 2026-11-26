# def find_largest_smallest(numbers):
#     largest = numbers[0]
#     smallest = numbers[0]
#     if not numbers:
#         return None, None

#     for number in numbers:
#         if number > largest:
#             largest = number
            
#         if number < smallest:
#             smallest = number

#     return largest, smallest


# print(find_largest_smallest([-4, 9, 2, 7]))   # expect (9, -4)

def second_largest(numbers):
    largest = None
    second = None

    for number in numbers:
        if largest is None or number > largest:
            second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    return second


print(second_largest([4, 9, 2, 7]))   # expect 7