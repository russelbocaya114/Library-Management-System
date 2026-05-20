# Library Management System - Flowcharts

This directory contains visual flowcharts for each feature of the Library Management System.

## Flowchart Files

1. **_01_add_book.svg** - Add Book Feature
   - Process: Display menu → Input book details → Create Book object → Store in dictionary
   - Output: Confirmation message

2. **_02_register_member.svg** - Register Member Feature
   - Process: Display menu → Input member details → Create Member object → Store in dictionary
   - Output: Confirmation message

3. **_03_borrow_book.svg** - Borrow Book Feature
   - Process: Display menu → Input book and member IDs → Validate both exist → Check availability → Create Loan
   - Decision Points: Book found? Member found? Book available?
   - Error Handling: BookNotFoundError, MemberNotFoundError, BookUnavailableError

4. **_04_return_book.svg** - Return Book Feature
   - Process: Display menu → Input loan ID → Validate loan exists → Update book and loan status
   - Output: Confirmation message

5. **_05_view_book.svg** - View Books Feature
   - Process: Display menu → Get all books → Check if empty → Iterate and display each book
   - Display Info: Book ID, Title, Author, Availability Status (Available/Borrowed)

6. **_06_view_member.svg** - View Members Feature
   - Process: Display menu → Get all members → Check if empty → Iterate and display each member
   - Display Info: Member ID, Name, Email

7. **_07_view_loan.svg** - View Loans Feature
   - Process: Display menu → Get all loans → Check if empty → Iterate and display each loan
   - Display Info: Loan ID, Member name, Book title, Loan Status (Active/Closed)

8. **_08_exit.svg** - Exit Feature
   - Process: Display menu → Display closing message → Break loop → Terminate program
   - Output: "Program closed."

## Color Legend

- **Green (Start/End)**: Beginning and ending points
- **Blue (Process)**: Processing operations and decisions
- **Orange (Input/Output)**: User input and system output
- **Red (Decision)**: Conditional branches
- **Light Red (Error)**: Error handling branches

## How to View

These SVG files can be viewed in:
- Web browsers (Chrome, Firefox, Safari, Edge)
- GitHub's web interface
- Any SVG viewer or image viewer
- Text editors (to view/edit the XML code)

## Integration with Code

Each flowchart corresponds directly to a feature in `main.py` and is implemented through the `LibraryService` class.
