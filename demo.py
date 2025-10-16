import operations

# Add books
print(operations.add_book("001", "Game of Thrones", "Dragon", "Fiction", 3))
print(operations.add_book("002", "Titanic", "Romero", "Non-Fiction", 2))

# Add members
print(operations.add_member(1, "Osman Sheriff", "osmansheriff@gmail.com.com"))
print(operations.add_member(2, "Ibrahim Yusuiff", "Ibrahimyusuiff@gmail.com"))

# Borrow books
print(operations.borrow_book("001", 1))  # Should work
print(operations.borrow_book("002", 1))  # Should work
print(operations.borrow_book("002", 1))  # Error: No copies left

# Search for a book
print(operations.search_book("Game"))

# Update a book
print(operations.update_book("001", title="Game of Thrones"))

# Return a book
print(operations.return_book("001", 1))  # Should work

# Delete a book
print(operations.delete_book("001"))  # Should work after return
print(operations.delete_book("003"))  # Error: Book not found
# Try to borrow with max limit
print(operations.borrow_book("001", 1))  # Should work
print(operations.borrow_book("002", 1))  # Should fail: 3 books limit