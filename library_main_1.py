import library_utils_1

issue_day = 10
return_day = 31

late = library_utils_1.days_late(issue_day, return_day)
fine = library_utils_1.fine_amount(late)

print("Days Late:", late)
print("Total Fine: ₹", fine)