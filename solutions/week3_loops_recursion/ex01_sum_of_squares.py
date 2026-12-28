"""
Exercise 3.1: Sum of squares

Add up the squares of all whole numbers from 0 up to, but not including, a given
number.
"""

def squares(n):
    """
    Parameters:
        n (int): Input number, the base

    Returns:
        n**2 (int): Square of the base
    """
    return n**2


def sum_squares(x):
    """
    Parameters:
        x (int): The upper limit (exclusive) of the range of numbers

    Returns:
        int: The sum of squares from 0 to (x-1)
    """

    input = x
    sum = 0
    num = 0

    while num < input:

        a = squares(num)
        sum += a
        #print("Loop run number: " + str(num))
        num += 1

    return sum


print("Run 1")
print(sum_squares(5),end="\n\n")

print("Run 2")
print(sum_squares(10),end="\n\n")


print("Run 3")
print(sum_squares(25),end="\n\n")
