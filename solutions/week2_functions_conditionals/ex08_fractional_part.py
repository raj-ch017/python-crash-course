"""
Exercise 2.8: Fractional part

Divide one number by another and return only the fractional part of the result.
Return 0 if the denominator is 0.
"""

def fractional_part(numerator,denominator):
    """
    Parameters:
        numerator (float or int): The numerator of the division
        denominator (float or int): The denominator of the division

    Returns:
        The fractional part of the division (float) if the
        denominator is not zero, otherwise 0
    """

    if denominator == 0:
        return 0

    mod_r = numerator % denominator
    frac_r = mod_r / denominator

    if frac_r == 0:
        return int(frac_r)

    return frac_r


# Should be 0
print("Run 1")
print(fractional_part(5, 5),end="\n\n")

# Should be 0.25
print("Run 2")
print(fractional_part(5, 4),end="\n\n")

# Should be 0.66...
print("Run 3")
print(fractional_part(5, 3),end="\n\n")

# Should be 0.5
print("Run 4")
print(fractional_part(5, 2),end="\n\n")

# Should be 0
print("Run 5")
print(fractional_part(5, 0),end="\n\n")

# Should be 0
print("Run 6")
print(fractional_part(0, 5),end="\n\n")
