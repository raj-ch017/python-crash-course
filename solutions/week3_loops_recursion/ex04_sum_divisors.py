"""
Exercise 3.4: Sum of divisors

Add up all the divisors of a number, leaving out the number itself.
"""

def sum_divisors(input_num):
    """
    Parameters:
        input_num (int): A positive integer

    Returns:
        An integer representing the sum of all
        positive divisors of the input number
    """

    sum = 0
    div = 1

    while div < input_num:

        if (input_num % div == 0):

            sum += div
            div += 1

        else:

            div += 1

    return sum


# Should return 0
print("Run 1")
print(sum_divisors(0),end="\n\n")

# Should sum of 1 = 1
print("Run 2")
print(sum_divisors(3),end="\n\n")

# Should sum of 1+2+3+4+6+9+12+18 = 55
print("Run 3")
print(sum_divisors(36),end="\n\n")

# Should be sum of 2+3+6+17+34+51 = 114
print("Run 4")
print(sum_divisors(102),end="\n\n")
