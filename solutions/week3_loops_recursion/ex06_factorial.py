"""
Exercise 3.6: Factorials

Write a function that returns the factorial of a number, then print the
factorials of 0 to 9.
"""

def factorial(n):
    """
    Calculates the factorial of a given integer.

    Parameters:
        n (int): The integer to calculate the factorial of.

    Returns:
        result (int): The factorial of the given integer.
    """

    result = 1
    in1= n + 1

    if n==0:
        return result

    for x in range(1,in1):
        result = result * x

    return result


for j in range(10):

    output = factorial(j)
    print("Factorial of",j," = ",output)
