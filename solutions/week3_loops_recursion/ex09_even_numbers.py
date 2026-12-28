"""
Exercise 3.9: Even numbers

Return all positive even numbers up to a maximum, as one string separated by
spaces.
"""

def even_numbers(maximum):
    """
    Parameters:
        maximum (int): The maximum number to consider

    Returns:
        str: A space-separated string of even numbers
        from 2 to 'maximum'
    """

    return_string = ""

    for x in range(2,maximum+1):

        if x % 2 == 0:
            return_string += str(x) + " "

    return return_string.strip()


# Should be 2 4 6
print("Run 1")
print(even_numbers(6),end="\n\n")

# Should be 2 4 6 8 10
print("Run 2")
print(even_numbers(10),end="\n\n")

# No numbers displayed
print("Run 3")
print(even_numbers(1),end="\n\n")

# Should be 2
print("Run 4")
print(even_numbers(3),end="\n\n")

# No numbers displayed
print("Run 5")
print(even_numbers(0),end="\n\n")
