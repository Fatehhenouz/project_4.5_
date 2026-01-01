class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True

    def borrow_book(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        self.available = True

    def __str__(self):
        if self.available:
            status = "Available"
        else:
            status = "Borrowed"
        return f"[{self.book_id}] {self.title} - {self.author} ({status})"

