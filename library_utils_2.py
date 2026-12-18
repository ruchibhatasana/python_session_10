def issue_book(register, member, title, issue_day):
    book = {
        "member": member,
        "title": title,
        "issue_day": issue_day
    }

    register.append(book)


def books_of(register, member):
    titles = []

    for book in register:
        if book["member"] == member:
            titles.append(book["title"])

    return titles