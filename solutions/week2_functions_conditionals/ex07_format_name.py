"""
Exercise 2.7: Format a name

Return a name as "Name: last, first". If only one of the two names is given,
return just that one. If both are empty, return an empty string.
"""

def format_name(first_name,last_name):
    """
    Parameters:
        first_name(str): The first name of the person
        last_name (str): The last name of the person

    Returns:
        str: A formatted string in the format
        "Name: last_name, first_name" or "Name: last_name" or "Name: first_name"
        or an empty string.
    """

    if len(first_name) > 0 and len(last_name) > 0:
        name = "Name: " + last_name + ", " + first_name
        return name

    elif len(first_name)==0 and len(last_name) > 0:
        name = "Name: " + last_name
        return name

    elif len(first_name) > 0 and len(last_name)==0:
        name = "Name: " + first_name
        return name

    else:
        return ""


# Should return the string "Name: Hemingway, Ernest"
print("Run 1")
print(format_name("Ernest", "Hemingway"),end="\n\n")

# Should return the string "Name: Madonna"
print("Run 2")
print(format_name("", "Madonna"),end="\n\n")

# Should return the string "Name: Voltaire"
print("Run 3")
print(format_name("Voltaire", ""),end="\n\n")

# Should return an empty string
print("Run 4")
print(format_name("", ""),end="\n\n")
