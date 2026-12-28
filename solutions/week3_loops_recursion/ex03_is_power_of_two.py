"""
Exercise 3.3: Is it a power of two?

Check whether a number is a power of two by halving it for as long as it is even.
"""

def is_power_of_two(in_num):
    """
    Parameters:
        in_num (int): The number to be checked

    Returns:
        bool: True if in_num is a power of two,
              False otherwise
    """


    while (in_num != 0) and (in_num % 2 == 0):
        in_num = in_num / 2

    if in_num == 1:
        return True

    return False


# Should be False
print("Run 1")
print(is_power_of_two(0),end="\n\n")

# Should be True
print("Run 2")
print(is_power_of_two(1),end="\n\n")

# Should be True
print("Run 3")
print(is_power_of_two(8),end="\n\n")

# Should be False
print("Run 4")
print(is_power_of_two(9),end="\n\n")
