"""Loan class representing a book loan transaction."""

from datetime import datetime

class Loan:
    """Represents a loan transaction between a member and a book."""
    
    def __init__(self, loan_id, book, member):
        """
        Initialize a Loan object.
        
        Args:
            loan_id (str): Unique identifier for the loan
            book (Book): The book being borrowed
            member (Member): The member borrowing the book
        """
        self.loan_id = loan_id
        self.book = book
        self.member = member
        self.borrow_date = datetime.now()
        self.return_date = None
        self.is_active = True  # Loan is active until the book is returned
    
    def close_loan(self):
        """Close the loan by setting the return date and marking as inactive."""
        self.return_date = datetime.now()
        self.is_active = False
    
    def __str__(self):
        """Return a string representation of the loan."""
        status = "Active" if self.is_active else "Closed"
        return f"{self.loan_id} - {self.member.name} borrowed {self.book.title} [{status}]"
    
    def __repr__(self):
        """Return a developer-friendly representation of the loan."""
        return f"Loan('{self.loan_id}', Book('{self.book.book_id}'), Member('{self.member.member_id}'), active={self.is_active})"
