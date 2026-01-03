from library import Library
from book import Book
from user import User

library = Library()

library.add_book(Book(1, "Introduction to Stochastic Differential Equations", "Bernt Øksendal"))
library.add_book(Book(2, "Basics of Stochastic Differential Equations", "John Smith"))

library.add_user(User(1, "Fateh"))
library.add_user(User(2, "Hamada"))

library.borrow_book(1, 1)

library.display_status()

library.return_book(1)

library.display_status()
