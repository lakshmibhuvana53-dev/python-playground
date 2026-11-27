class Book:
    def __init__(self, title, author, year=None):
        self.title = title
        self.author = author
        self.year = year

    def display(self):
        print(f"Title : {self.title}")
        print(f"Author: {self.author}")
        if self.year is not None:
            print(f"Year  : {self.year}")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        if book not in self.books:
            self.books.append(book)

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def remove_book(self, title):
        book = self.find_book(title)
        if book is None:
            return False
        self.books.remove(book)
        return True


library = Library()

books = [
    Book("Wings of Fire", "A. P. J. Abdul Kalam", 2000),
    Book("Atomic Habits", "James Clear", 2016),
    Book("The Alchemist", "Paulo Coelho", 2014),
    Book("The Alchemist", "Paulo Coelho", 2014)
    
]

for book in books:
    library.add_book(book)
    book.display()
    print("-" * 30)