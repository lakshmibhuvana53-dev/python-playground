# def duplicates(items):
#     result = []

#     for item in items:
#         if item not in result:
#             result.append(item)

#     return result


# print(duplicates([3, 1, 3, 2, 1]))   # expect [3, 1, 2]

def remove_duplicates(items):
    seen = set()
    result = []

    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
            

    return result

print(remove_duplicates([5,5,5]))   # expect [5]