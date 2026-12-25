# Project 2
# Expense Tracker

total = 0

while True:
    try:
        expense = input("Enter your expense: ")

        if expense == "quit":
            print("Goodbye")
            break

        else:
            expense = int(expense)
            total += expense
            print("Total expense =", total)

    except ValueError:
        print("Please enter a valid number!")

print("Final total spent =", total)