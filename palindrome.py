def reversed_palindrome(s):
    reversed_string = ""
    for char in s:
        reversed_string = char + reversed_string

    return reversed_string == s

# print(reversed_palindrome("racecar"))  # True
# print(reversed_palindrome("hello"))    # False

def is_palindrome(s):
    cleaned_string = ""
    for char in s:
        if char.isalnum(): #check if the character is alphanumeric
            cleaned_string += char.lower()

    length = len(cleaned_string)
    left = 0
    right = len(cleaned_string) - 1

    while left < right:
        if cleaned_string[left] != cleaned_string[right]:
            return False

        left += 1
        right -=1

    return True

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
print(is_palindrome("No 'x' in Nixon"))  # True

