"""Book class representing a book in the library."""

class Book:
    """Represents a book with an ID, title, author, and availability status."""
    
    def __init__(self, book_id, title, author):
        """
        Initialize a Book object.
        
        Args:
            book_id (str): Unique identifier for the book
            title (str): Title of the book
            author (str): Author of the book
        """
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True  # Book is available by default
    
    def borrow(self):
        """Mark the book as borrowed (unavailable)."""
        self.available = False
    
    def return_book(self):
        """Mark the book as returned (available)."""
        self.available = True
    
    def __str__(self):
        """Return a string representation of the book."""
        status = "Available" if self.available else "Borrowed"
        return f"{self.book_id} - {self.title} by {self.author} [{status}]"
    
    def __repr__(self):
        """Return a developer-friendly representation of the book."""
        return f"Book('{self.book_id}', '{self.title}', '{self.author}', available={self.available})"
