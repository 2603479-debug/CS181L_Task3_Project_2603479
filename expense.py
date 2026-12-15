
print("Simple Expense Tracker")

food = float(input("Enter food expense: "))
transport = float(input("Enter transport expense: "))
other = float(input("Enter other expense: "))

total = food + transport + other

print("Total Expenses: PKR", total)
budget = float(input("Enter your budget: "))

if total > budget:
    print("Warning: Budget exceeded!")
else:
    print("You are within your budget.")
    remaining = budget - total

if remaining >= 0:
    print("Remaining Budget: PKR", remaining)
else:
    print("Overspent Amount: PKR", abs(remaining))