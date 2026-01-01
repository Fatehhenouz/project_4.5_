This class diagram represents a simple digital library system.

The Book class is used to represent a book in the library. It contains basic information such as the book id, title, author, and whether the book is available or not.

The User class represents a person who uses the library. It stores the user id and name.

The Loan class represents the borrowing of a book. It connects one book with one user, which helps to know which user borrowed which book.

The Library class is the main class of the system. It manages all books, users, and loans. Through this class, we can add books, register users, borrow books, return books, and display the current state of the library.

The relationships between the classes are simple and reflect how a real library works. A library contains many books and users, and it manages many loans. Each loan is linked to one book and one user.