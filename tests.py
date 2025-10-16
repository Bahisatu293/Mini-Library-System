import operations

# Reset data for testing
operations.books = {}
operations.members = []
operations.genres = ('Fiction', 'Non-Fiction', 'Sci-Fi')

# Test 1: Add a book successfully
operations.add_book("001", "Game Of Thrones", "Dragons", "Fiction", 3)
assert "001" in operations.books, "Test 1 Failed: Book not added!"

# Test 2: Borrow when no copies left fails
operations.add_book("002", "Titanic", "Romeo", "Non-Fiction", 0)
assert operations.borrow_book("002", 1) == "No copies available!", "Test 2 Failed: Should not allow borrowing!"

# Test 3: Add a member successfully
operations.add_member(1, "Isatu Bah", "isatubah@gmail.com")
assert any(m['member_id'] == 1 for m in operations.members), "Test 3 Failed: Member not added!"

# Test 4: Borrow with 3-book limit fails
operations.add_book("003", "Spider Man", "Disney", "Sci-Fi", 4)
operations.add_member(2, "Alfinah Hannah", "AlfinahHannah@.com")
operations.borrow_book("003", 2)
operations.borrow_book("003", 2)
operations.borrow_book("003", 2)
assert operations.borrow_book("003", 2) == "Member has reached the borrowing limit (3 books)!", "Test 4 Failed: Should respect 3-book limit!"

# Test 5: Return a book updates copies
operations.borrow_book("001", 1)
operations.return_book("001", 1)
assert operations.books["001"]["total_copies"] == 3, "Test 5 Failed: Copy count not updated after return!"

