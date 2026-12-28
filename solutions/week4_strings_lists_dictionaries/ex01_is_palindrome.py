"""
Exercise 4.1: Palindromes

Check whether a string reads the same forwards and backwards, ignoring capital
letters and spaces.
"""

def is_palindrome(input_string):

    """
    Parameters:
        input_string (str): A string to be checked

    Returns:
        True if input_string is palindrome,
        False otherwise.
    """

    actual_input_string = input_string.lower()
    str_len = len(actual_input_string)
    str_ind = str_len-1

    new_string = ""
    actual_reverse = ""

    reverse_string = actual_input_string[str_ind::-1]
    reversing1 = reverse_string.split()

    for letter in actual_input_string:

        if letter != " ":
            new_string = new_string + letter

    for letter in reversing1:
        actual_reverse = actual_reverse + letter

    if new_string == actual_reverse:
            return True
    else:
        return False


# Should be True
print("Is 'Never Odd or Even' a palindrome? - ",is_palindrome("Never Odd or Even"),end="\n\n")

# Should be False
print("Is 'abc' a palindrome? - ",is_palindrome("abc"),end="\n\n")

# Should be True
print("Is 'kayak' a palindrome? - ",is_palindrome("kayak"))
