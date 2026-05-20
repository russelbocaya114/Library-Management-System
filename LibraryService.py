"""LibraryService class for managing library operations."""

from Book import Book
from Member import Member
from Loan import Loan

class BookNotFoundError(Exception):
    """Exception raised when a book is not found."""
    pass

class MemberNotFoundError(Exception):
    """Exception raised when a member is not found."""
    pass

class BookUnavailableError(Exception):
    """Exception raised when a book is not available for borrowing."""
    pass

class LoanNotFoundError(Exception):
    """Exception raised when a loan is not found."""
    pass

class LibraryService:
    """Service class for managing books, members, and loans."""
    
    def __init__(self):
        """Initialize the LibraryService with empty collections."""
        self._books = {}  # Dictionary: book_id -> Book object
        self._members = {}  # Dictionary: member_id -> Member object
        self._loans = []  # List of Loan objects
        self._loan_counter = 0  # Counter for generating loan IDs
    
    # ==================== BOOK OPERATIONS ====================
    
    def add_book(self, book_id, title, author):
        """
        Add a new book to the library.
        
        Args:
            book_id (str): Unique identifier for the book
            title (str): Title of the book
            author (str): Author of the book
        
        Raises:
            ValueError: If book_id already exists
        """
        if book_id in self._books:
            raise ValueError(f"Book with ID {book_id} already exists.")
        
        book = Book(book_id, title, author)
        self._books[book_id] = book
        return f"Book added: {title}"
    
    def view_books(self):
        """
        Get a list of all books in the library.
        
        Returns:
            list: List of Book objects
        """
        return list(self._books.values())
    
    # ==================== MEMBER OPERATIONS ====================
    
    def register_member(self, member_id, name, email):
        """
        Register a new member to the library.
        
        Args:
            member_id (str): Unique identifier for the member
            name (str): Full name of the member
            email (str): Email address of the member
        
        Raises:
            ValueError: If member_id already exists
        """
        if member_id in self._members:
            raise ValueError(f"Member with ID {member_id} already exists.")
        
        member = Member(member_id, name, email)
        self._members[member_id] = member
        return f"Member registered: {name}"
    
    def view_members(self):
        """
        Get a list of all members in the library.
        
        Returns:
            list: List of Member objects
        """
        return list(self._members.values())
    
    # ==================== BORROW OPERATIONS ====================
    
    def borrow_book(self, book_id, member_id):
        """
        Process a book borrowing request.
        
        Args:
            book_id (str): ID of the book to borrow
            member_id (str): ID of the member borrowing the book
        
        Returns:
            str: Success message
        
        Raises:
            BookNotFoundError: If book is not found
            MemberNotFoundError: If member is not found
            BookUnavailableError: If book is already borrowed
        """
        # Lookup book
        book = self._books.get(book_id)
        if book is None:
            raise BookNotFoundError("Book not found.")
        
        # Lookup member
        member = self._members.get(member_id)
        if member is None:
            raise MemberNotFoundError("Member not found.")
        
        # Check if book is available
        if not book.available:
            raise BookUnavailableError("Book is already borrowed.")
        
        # Create loan
        self._loan_counter += 1
        loan_id = f"L{self._loan_counter:03d}"
        loan = Loan(loan_id, book, member)
        
        # Mark book as borrowed
        book.borrow()
        
        # Add loan to list
        self._loans.append(loan)
        
        return f"{member.name} borrowed {book.title}"
    
    # ==================== RETURN OPERATIONS ====================
    
    def return_book(self, loan_id):
        """
        Process a book return request.
        
        Args:
            loan_id (str): ID of the loan to close
        
        Returns:
            str: Success message
        
        Raises:
            LoanNotFoundError: If loan is not found
        """
        # Find the loan
        loan = None
        for l in self._loans:
            if l.loan_id == loan_id:
                loan = l
                break
        
        if loan is None:
            raise LoanNotFoundError(f"Loan {loan_id} not found.")
        
        # Close the loan
        loan.close_loan()
        
        # Mark book as available
        loan.book.return_book()
        
        return f"{loan.member.name} returned {loan.book.title}"
    
    def view_loans(self):
        """
        Get a list of all loans (active and closed).
        
        Returns:
            list: List of Loan objects
        """
        return list(self._loans)
