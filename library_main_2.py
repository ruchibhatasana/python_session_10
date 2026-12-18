from library_utils_2 import issue_book, books_of

register = []

# Issue 5 books to 3 members
issue_book(register, "Riya", "Python Basics", "Monday")
issue_book(register, "Riya", "Data Science", "Tuesday")

issue_book(register, "Aarav", "Computer Fundamentals", "Monday")
issue_book(register, "Aarav", "Web Development", "Wednesday")

issue_book(register, "Meera", "Database Management", "Thursday")

# Display books of each member
members = ["Riya", "Aarav", "Meera"]

for member in members:
    print("\nMember:", member)
    print("Books:", books_of(register, member))