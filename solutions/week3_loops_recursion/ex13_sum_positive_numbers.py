"""
Exercise 3.13: Sum down to one

Use recursion to add up all the whole numbers from a given number down to 1.
"""

def sum_positive_numbers(n):

    if n < 1:
        return 0

    return n + sum_positive_numbers(n-1)


# Should be 6
print("Run 1")
print(sum_positive_numbers(3),end="\n\n")


# Should be 15
print("Run 2")
print(sum_positive_numbers(5),end="\n\n")
