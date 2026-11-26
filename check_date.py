from datetime import datetime


def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, "%d-%m-%Y")
        return True
    except ValueError:
        return False


print(is_valid_date("25-12-2026"))   # expect True
print(is_valid_date("31-02-2026"))   # expect False