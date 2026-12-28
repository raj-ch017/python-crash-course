"""
Exercise 3.7: Count the digits

Count how many digits a non-negative whole number has.
"""

def digits(n):
    """
    Computes the number of digits in a non-negative integer.

    Parameters:
        n (int): The integer to count the digits of.

    Returns:
        int: The number of digits in n.
    """
    count = 0

    if n <= 9:
        count = 1

    if n > 9:

        while (n > 0):
         n = n // 10
         count = count + 1

    return count


# Should be 2
print("Run 1")
print(digits(25),end="\n\n")

# Should be 3
print("Run 2")
print(digits(144),end="\n\n")

# Should be 5
print("Run 3")
print(digits(10000),end="\n\n")

# Should be 1
print("Run 4")
print(digits(0))
