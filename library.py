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