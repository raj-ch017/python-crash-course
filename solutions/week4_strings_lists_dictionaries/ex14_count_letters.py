"""
Exercise 4.14: Count the letters

Count how often each letter appears in a text. Treat capital and small letters
as the same, and ignore everything that is not a letter.
"""

def count_letters(text):
    """
    Parameters:
        text (str): A string of length n containing letters, blank spaces,
        numbers and punctuation

    Return:
        A dictionary where the keys are lowercase letters that appear
        in the input string, and the values are the frequency of
        those letters.
    """

    result = {}
    text_lower = text.lower()
    text_in_list = text_lower.split()

    for words in text_in_list:

        for letter in words:

            if letter.isalpha():
                count = 1

                if letter not in result:
                    result[letter] = count

                else:
                    character = result[letter]
                    count = character + 1
                    result[letter] = count
    return result


# Should be {'a': 2, 'b': 2, 'c': 2}
print("Run 1")
print("Output: {}".format(count_letters("AaBbCc")),end="\n\n")


# Should be {'m': 1, 'a': 1, 't': 1, 'h': 1, 'i': 1, 's': 1, 'f': 1, 'u': 1, 'n': 1}
print("Run 2")
print("Output: {}".format(count_letters("Math is fun! 2+2=4")),end="\n\n")

# Should be {'t': 2, 'h': 1, 'i': 2, 's': 3, 'a': 1, 'e': 3, 'n': 2, 'c': 1}
print("Run 3")
print("Output: {}".format(count_letters("This is a sentence.")),end="\n\n")
