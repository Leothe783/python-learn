def calculate_due(total_bill, amount_paid):
    due = total_bill - amount_paid
    return due


bill = float(input("Enter the total bill amount: "))
paid = float(input("Enter the amount paid: "))

due_amount = calculate_due(bill, paid)
print("Customer due amount is:", due_amount)