"""
Exercise 3.2: Prime factors

Print the prime factors of a number in increasing order, repeating a factor as
many times as it divides the number.
"""

def print_prime_factors(number):
    """
    Parameters:
        number (int): A positive integer for which to
        find the prime factors

    Returns:
        str: A message indicating the function has finished
        execution
    """

    factor = 2

    while factor <= number:

        if number % factor == 0:

            print(factor)

            number = number / factor

        else:

            factor += 1

    print("\n","Done\n\n")


# Should print 2, 2, 5 and 5
print("Run 1 | Input: 100")
print_prime_factors(100)

# Should print 5, 5, 5
print("Run 2 | Input: 125")
print_prime_factors(125)

# Should print 2, 2, 3, 3, 3, 5
print("Run 3 | Input: 540")
print_prime_factors(540)
