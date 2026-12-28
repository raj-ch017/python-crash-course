"""
Exercise 2.10: Longest of three words

Return the longest of three words. If there is a tie, return the one that comes
first.
"""

def longest_word(word1, word2, word3):
    """
    Returns the longest word among the given three words

    Parameters:
        word1 (str): String representing the first word
        word2 (str): String representing the second word
        word3 (str): String representing the third word

    Returns:
        The longest word. In case of a tie,
        the first longest encountered is returned.
    """

    if len(word1) >= len(word2) and len(word1) >= len(word3):
        word = word1

    elif len(word1) < len(word2) and len(word2) >= len(word3):
        word = word2

    else:
        word = word3

    return(word)


# Should return 'chair'
print("Run 1")
print(longest_word("chair", "couch", "table"),end="\n\n")

# Should return 'beyond'
print("Run 2")
print(longest_word("bed", "bath", "beyond"),end="\n\n")

# Should return 'notebook'
print("Run 3")
print(longest_word("laptop", "notebook", "desktop"),end="\n\n")
