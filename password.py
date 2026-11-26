def is_valid_password(password):
    if len(password) < 8:
        return False

    has_digit = False
    has_upper = False
    has_special = False

    for char in password:
        if char.isdigit():
            has_digit = True
        if  not char.isupper():
            has_upper = True
        if not char.isalnum():
            has_special = True

    return has_digit and has_upper and has_special


print(is_valid_password("Hello@123"))   # expect True
print(is_valid_password("hello123"))   # expect False