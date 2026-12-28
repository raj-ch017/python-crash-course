"""
Exercise 2.2: Split the bill

Two friends share a restaurant bill of 47.28 dollars and leave a 15% tip.
Print how much each of them pays.
"""

bill = 47.28
tip = (0.15*bill)
total = bill + tip
share = total/2

print("Each person needs to pay: $" + str(share))
