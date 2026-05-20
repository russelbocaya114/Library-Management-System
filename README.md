# Library Management System

A comprehensive command-line library management system that allows users to manage books, members, and book loans.

## Features

### 1. **Add Book** (Flowchart: `_01_add_book.svg`)
- Add new books to the library database
- Each book has:
  - Unique Book ID
  - Title
  - Author
  - Availability status (initially set to `True`)
- Displays confirmation message upon successful addition

### 2. **Register Member** (Flowchart: `_02_register_member.svg`)
- Register new library members
- Each member has:
  - Unique Member ID
  - Full Name
  - Email Address
- Displays confirmation message upon successful registration

### 3. **Borrow Book** (Flowchart: `_03_borrow_book.svg`)
- Process book borrowing requests
- Validates:
  - Book exists in system
  - Member exists in system
  - Book is available for borrowing
- Creates a loan record with:
  - Unique Loan ID (format: `L001`, `L002`, etc.)
  - Borrow date and time
  - Associated book and member
- Sets book availability to `False`
- Handles errors gracefully with custom exceptions

### 4. **Return Book** (Flowchart: `_04_return_book.svg`)
- Process book return requests
- Validates loan exists
- Updates loan status to closed
- Sets book availability back to `True`
- Records return date and time

### 5. **View Books** (Flowchart: `_05_view_book.svg`)
- Display all books in the library
- Shows:
  - Book ID
  - Title
  - Author
  - Current availability status (Available/Borrowed)
- Handles empty database gracefully

### 6. **View Members** (Flowchart: `_06_view_member.svg`)
- Display all registered members
- Shows:
  - Member ID
  - Name
  - Email address
- Handles empty database gracefully

### 7. **View Loans** (Flowchart: `_07_view_loan.svg`)
- Display all loans (active and closed)
- Shows:
  - Loan ID
  - Member name who borrowed
  - Book title borrowed
  - Loan status (Active/Closed)
- Handles empty loan list gracefully

### 8. **Exit** (Flowchart: `_08_exit.svg`)
- Gracefully exit the program
- Displays goodbye message
- Program terminates cleanly

## Architecture

### Class Structure

#### `Book` (Book.py)
- Represents a book in the library
- Attributes: `book_id`, `title`, `author`, `available`
- Methods: `borrow()`, `return_book()`

#### `Member` (Member.py)
- Represents a library member
- Attributes: `member_id`, `name`, `email`

#### `Loan` (Loan.py)
- Represents a book loan transaction
- Attributes: `loan_id`, `book`, `member`, `borrow_date`, `return_date`, `is_active`
- Methods: `close_loan()`

#### `LibraryService` (LibraryService.py)
- Main service class managing all library operations
- Maintains collections:
  - `_books`: Dictionary of books (book_id -> Book)
  - `_members`: Dictionary of members (member_id -> Member)
  - `_loans`: List of loans
- Methods for all CRUD operations

### Custom Exceptions
- `BookNotFoundError`: Raised when a book is not found
- `MemberNotFoundError`: Raised when a member is not found
- `BookUnavailableError`: Raised when book is already borrowed
- `LoanNotFoundError`: Raised when a loan is not found

## Usage

### Running the Program
```bash
python main.py
```

### Example Workflow

1. **Add Books**
   ```
   Choice: 1
   Book ID: B001
   Title: The Great Gatsby
   Author: F. Scott Fitzgerald
   ```

2. **Register Members**
   ```
   Choice: 2
   Member ID: M001
   Name: John Doe
   Email: john@example.com
   ```

3. **Borrow a Book**
   ```
   Choice: 3
   Book ID: B001
   Member ID: M001
   Output: John Doe borrowed The Great Gatsby
   ```

4. **View Books**
   ```
   Choice: 5
   Output: List of all books with availability status
   ```

5. **View Loans**
   ```
   Choice: 7
   Output: L001 - John Doe borrowed The Great Gatsby [Active]
   ```

6. **Return a Book**
   ```
   Choice: 4
   Loan ID: L001
   Output: John Doe returned The Great Gatsby
   ```

## Error Handling

The system includes comprehensive error handling:
- Input validation for all user entries
- Custom exceptions for business logic errors
- Graceful error messages for user feedback
- Prevention of duplicate IDs
- Prevention of borrowing unavailable books

## Data Flow

```
User Input
    ↓
  main.py (Menu & Input)
    ↓
LibraryService (Business Logic)
    ↓
Book/Member/Loan Classes (Data Models)
    ↓
Output to User
```

## File Structure

```
Library-Management-System/
├── main.py                 # Main entry point
├── Book.py                 # Book class
├── Member.py               # Member class
├── Loan.py                 # Loan class
├── LibraryService.py       # Service layer
├── README.md               # This file
└── flowcharts/             # Visual flowchart diagrams
    ├── _01_add_book.svg
    ├── _02_register_member.svg
    ├── _03_borrow_book.svg
    ├── _04_return_book.svg
    ├── _05_view_book.svg
    ├── _06_view_member.svg
    ├── _07_view_loan.svg
    └── _08_exit.svg
```

## Requirements

- Python 3.7+
- No external dependencies required (uses only Python standard library)

## Future Enhancements

- Persistent storage (database integration)
- Due date and late fee calculation
- Member borrowing history
- Search and filter functionality
- Book reservation system
- Multi-user access with authentication
- GUI interface
- Reporting and analytics

## License

This project is open source and available for educational purposes.
