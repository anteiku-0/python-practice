print("Expense Tracker & Analyzer")

# TODO 1: Create an empty list to store the user's expenses.

# TODO 2: Write a while-loop to collect expenses until the user types "done" (case-insensitive):
#         - Ask the user to enter an expense amount or "done" to finish.
#         - If the user enters "done", exit the loop immediately.
#         - Otherwise, convert the input to a float.
#         - Validate that the expense is greater than 0; if invalid, print an error and skip adding it.
#         - If valid, append the expense to your list.

# TODO 3: After the loop ends, check if the list is empty; if no expenses were entered, print a message and stop.

# TODO 4: If expenses exist, use a for-loop (not sum(), max(), or min()) to calculate:
#         - The total amount spent.
#         - The highest single expense.
#         - The lowest single expense.

# TODO 5: Calculate the average expense using the total and the number of items in the list.

# TODO 6: Print a summary displaying the count of expenses, total spent, average expense,
#         highest expense, and lowest expense (all dollar amounts formatted to 2 decimal places).

user_expenses = []

done_tracking = False

while done_tracking != True:
    user_entry = input('Enter expense amount or type "done" to finish adding your expenses.\n')
    if user_entry.casefold() == "done":
        done_tracking = True
    else:
        try:
            user_entry = float(user_entry)
            if user_entry <= 0:
                print("expense amount cannot be a negative value nor 0")
            else:
                user_expenses.append(user_entry)
        except ValueError:
            print("You must enter numeric values only or type done to continue")
            
if not user_expenses: #checks if list is empty
    print("Nothing was added to the list.")
else:
    total_amount_spent = 0

    highest_single_expense = user_expenses[0]

    lowest_single_expense = user_expenses[0]

    for expense in user_expenses:
        total_amount_spent += expense

        if expense < lowest_single_expense:
            lowest_single_expense = expense

        if expense > highest_single_expense:
            highest_single_expense = expense

average_expense = total_amount_spent / len(user_expenses)

print(f"{'Summary':^30}")
print(f"{'Total expense number: ':<25} {len(user_expenses)}")
print(f"{'Total amount spent: ':<25} ${total_amount_spent:.2f}")
print(f"{'Average expenses: ':<25} ${average_expense:.2f}")
print(f"{'Lowest single expense':<25} ${lowest_single_expense:.2f}")
print(f"{'Highest single expense: ':<25} ${highest_single_expense:.2f}")