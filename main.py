"""Main entry point for the Library Management System."""

from LibraryService import (
    LibraryService,
    BookNotFoundError,
    MemberNotFoundError,
    BookUnavailableError,
    LoanNotFoundError,
)

def display_menu():
    """Display the main menu and return user choice."""
    print("\n" + "="*50)
    print("     LIBRARY MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. View Members")
    print("7. View Loans")
    print("8. Exit")
    print("="*50)
    return input("Enter your choice (1-8): ").strip()

def add_book(service):
    """Add a new book to the library."""
    try:
        book_id = input("Enter Book ID: ").strip()
        title = input("Enter Book Title: ").strip()
        author = input("Enter Book Author: ").strip()
        
        if not book_id or not title or not author:
            print("❌ Error: All fields are required.")
            return
        
        message = service.add_book(book_id, title, author)
        print(f"✅ {message}")
    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def register_member(service):
    """Register a new member to the library."""
    try:
        member_id = input("Enter Member ID: ").strip()
        name = input("Enter Member Name: ").strip()
        email = input("Enter Member Email: ").strip()
        
        if not member_id or not name or not email:
            print("❌ Error: All fields are required.")
            return
        
        message = service.register_member(member_id, name, email)
        print(f"✅ {message}")
    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def borrow_book(service):
    """Process a book borrowing request."""
    try:
        book_id = input("Enter Book ID: ").strip()
        member_id = input("Enter Member ID: ").strip()
        
        if not book_id or not member_id:
            print("❌ Error: Book ID and Member ID are required.")
            return
        
        message = service.borrow_book(book_id, member_id)
        print(f"✅ {message}")
    except BookNotFoundError as e:
        print(f"❌ {e}")
    except MemberNotFoundError as e:
        print(f"❌ {e}")
    except BookUnavailableError as e:
        print(f"❌ {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def return_book(service):
    """Process a book return request."""
    try:
        loan_id = input("Enter Loan ID: ").strip()
        
        if not loan_id:
            print("❌ Error: Loan ID is required.")
            return
        
        message = service.return_book(loan_id)
        print(f"✅ {message}")
    except LoanNotFoundError as e:
        print(f"❌ {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def view_books(service):
    """Display all books in the library."""
    books = service.view_books()
    
    if not books:
        print("❌ No books found.")
        return
    
    print("\n" + "="*50)
    print("BOOKS:")
    print("="*50)
    for book in books:
        print(book)
    print("="*50)

def view_members(service):
    """Display all members in the library."""
    members = service.view_members()
    
    if not members:
        print("❌ No members found.")
        return
    
    print("\n" + "="*50)
    print("MEMBERS:")
    print("="*50)
    for member in members:
        print(member)
    print("="*50)

def view_loans(service):
    """Display all loans (active and closed)."""
    loans = service.view_loans()
    
    if not loans:
        print("❌ No loans found.")
        return
    
    print("\n" + "="*50)
    print("LOANS:")
    print("="*50)
    for loan in loans:
        print(loan)
    print("="*50)

def main():
    """Main function to run the Library Management System."""
    service = LibraryService()
    
    print("\n🎉 Welcome to the Library Management System!\n")
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            add_book(service)
        elif choice == "2":
            register_member(service)
        elif choice == "3":
            borrow_book(service)
        elif choice == "4":
            return_book(service)
        elif choice == "5":
            view_books(service)
        elif choice == "6":
            view_members(service)
        elif choice == "7":
            view_loans(service)
        elif choice == "8":
            print("\n👋 Program closed.")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 8.")

if __name__ == "__main__":
    main()
