"""
Exercise 4.10: Split an address

Split a street address into its house number and street name, and return
"house number X on street named Y".
"""

def format_address(address_string):
    """
    Parameters:
        address_string (str): A string representing the address
        with a numerica house number followed by the street name

    Returns:
        A formatted string containing the house number and
        the street name separated by the words
        "on street named".
    """

    list1 = address_string.split(" ")
    house_number = list1[0]
    list1.pop(0)
    street_number = " ".join(list1)
    address_str = "house number {} on street named {}".format(house_number,street_number)
    return address_str


# Should print: "house number 123 on street named Main Street"
print("Run 1")
print("Output Returned: {}".format(format_address("123 Main Street")),end="\n\n")

# Should print: "house number 1001 on street named 1st Ave"
print("Run 2")
print(format_address("1001 1st Ave"),end="\n\n")

# Should print "house number 55 on street named North Center Drive"
print("Run 3")
print(format_address("55 North Center Drive"))
