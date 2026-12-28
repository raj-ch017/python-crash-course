"""
Exercise 4.7: File permissions

Turn a file permission in octal notation, such as 755, into its letter form,
such as rwxr-xr-x.
"""

def octal_to_string(octal):

    """
    Convert an octal permission number to a string representation

    Parameter:
        octal (int): An octal number representing file permission bits

    Returns:
        str: A string representation of file permission bits

    """

    octal_in_str = str(octal)
    permission_list = []

    check_dict = {"0": "---", "1": "--x", "2": "-w-", "3": "-wx", "4": "r--", "5": "r-x", "6": "rw-", "7": "rwx"}

    for characters in octal_in_str:
        permission_list.append(check_dict[characters])

    output_str = "".join(permission_list)

    return output_str


# Should be rwxr-xr-x
print("Run 1")
print(octal_to_string(755),end="\n\n")

# Should be rw-r--r--
print("Run 2")
print(octal_to_string(644),end="\n\n")

# Should be rwxr-x---
print("Run 3")
print(octal_to_string(750),end="\n\n")

# Should be rw-------
print("Run 4")
print(octal_to_string(600))
