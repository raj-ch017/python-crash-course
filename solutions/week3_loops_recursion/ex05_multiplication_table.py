"""
Exercise 3.5: Multiplication table

Print the first five lines of the multiplication table for a number, stopping
early if a result goes above 25.
"""

def multiplication_table(input_number):
    """
    Parameters:
        input_number (int): An integer to generate
        the multiplication table for.

    Returns:
        None
    """

    multiplier = 1

    while multiplier <= 5:

        result = input_number * multiplier

        # Condition to exit out of the loop

        if result > 25:
            break

        print(str(input_number) + " x " + str(multiplier) + " = " + str(result))

        # increment the variable for the loop

        multiplier += 1

    print()


# Should print: 3x1=3 3x2=6 3x3=9 3x4=12 3x5=15
print("Run 1")
multiplication_table(3)

# Should print: 5x1=5 5x2=10 5x3=15 5x4=20 5x5=25
print("Run 2")
multiplication_table(5)

# Should print: 8x1=8 8x2=16 8x3=24
print("Run 3")
multiplication_table(8)
