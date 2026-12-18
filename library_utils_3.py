LOAN_DAYS = 14


def issue_book(register, member, title, issue_day):
    book = {
        "member": member,
        "title": title,
        "issue_day": issue_day
    }

    register.append(book)


def days_late(issue_day, return_day):
    total_days = return_day - issue_day - LOAN_DAYS

    if total_days > 0:
        return total_days
    else:
        return 0


def calculate_fine(late_days):
    return late_days * 5