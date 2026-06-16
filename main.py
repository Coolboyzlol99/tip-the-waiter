#Starting print
print("In this program I have decided tip amount of waiter using functions.")

#Define
def total_calc(bill_amount, tip_amount):
    total_amount = bill_amount + tip_amount
    return total_amount

bill_amount = int(input("Enter the bill: "))
tip_amount = int(input("Enter the tip: "))
total_amount = total_calc(bill_amount, tip_amount)
print("The total bill is", total_amount)