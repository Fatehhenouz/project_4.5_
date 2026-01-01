class Loan:
    def __init__(self, book, user):
        self.book = book
        self.user = user

    def __str__(self):
        return f"Book '{self.book.title}' is borrowed by {self.user.name}"
