import library_utils_3 as lib

register = []

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Issue book")
    print("2. Return book and show fine")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        member = input("Enter member name: ")
        title = input("Enter book title: ")
        issue_day = int(input("Enter issue day number: "))

        lib.issue_book(register, member, title, issue_day)

        print("Book issued successfully!")

    elif choice == "2":
        member = input("Enter member name: ")
        title = input("Enter book title: ")

        found = False

        for book in register:
            if book["member"] == member and book["title"] == title:
                return_day = int(input("Enter return day number: "))

                late = lib.days_late(
                    book["issue_day"], return_day
                )

                fine = lib.calculate_fine(late)

                print("Late days:", late)
                print("Fine: Rs.", fine)

                register.remove(book)
                found = True
                break

        if not found:
            print("Book record not found!")

    elif choice == "3":
        print("Thank you for using library!")
        break

    else:
        print("Invalid choice!")