from book import Book
from user import User
from loan import Loan

class Library:
    def __init__(self):
        self.books = []
        self.users = []
        self.loans = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book_id):
        new_books = []
        for b in self.books:
            if b.book_id != book_id:
                new_books.append(b)
        self.books = new_books

    def add_user(self, user):
        self.users.append(user)

    def borrow_book(self, book_id, user_id):
        book = None
        for b in self.books:
            if b.book_id == book_id and b.available:
                book = b
                break

        user = None
        for u in self.users:
            if u.user_id == user_id:
                user = u
                break

        if book and user:
            if book.borrow_book():
                loan = Loan(book, user)
                self.loans.append(loan)
                return True

        return False

    def return_book(self, book_id):
        for loan in self.loans:
            if loan.book.book_id == book_id:
                loan.book.return_book()
                self.loans.remove(loan)
                return True
        return False

    def display_status(self):
        print("\nBooks:")
        for book in self.books:
            print(book)

        print("\nActive Loans:")
        for loan in self.loans:
            print(loan)
