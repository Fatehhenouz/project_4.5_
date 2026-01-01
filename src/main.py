from library import Library
from book import Book
from user import User

library = Library()

library.add_book(Book(1, "Python Programming", "Guido van Rossum"))
library.add_book(Book(2, "Object Oriented Design", "Booch"))

library.add_user(User(1, "Ali"))
library.add_user(User(2, "Sara"))

library.borrow_book(1, 1)

library.display_status()

library.return_book(1)

library.display_status()
