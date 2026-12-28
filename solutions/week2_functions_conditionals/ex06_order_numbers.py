"""
Exercise 2.6: Put two numbers in order

Write a function that takes two numbers and returns them in increasing order.
"""

def order_numbers(number1, number2):
    """
    Returns two numbers in ascending order

    Parameters:
        number1 (int): A number
        number2 (int): A number

    Returns:
        Two numbers in ascending order
    """
    if number2 > number1:
        return number1, number2

    else:
        return number2, number1



smaller, bigger = order_numbers(888, 99)
print(smaller, bigger)
