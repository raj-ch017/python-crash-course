"""
Exercise 4.4: Pig Latin

Turn a sentence into Pig Latin: move the first letter of each word to the end,
then add "ay".
"""

def pig_latin(text):

    """
    A function that converts texts into pig latin by moving the
    first character of each word to the end and appending 'ay' to it.

    Parameters:
        text(str): The text to be converted into pig latin.

    Returns:
        str: The converted text in pig latin.
    """

    words = text.split(" ")
    say = []

    for word in words:

        first_char = word[0]
        word_to_add = word[1:]
        new_word = word_to_add + first_char + "ay"
        say.append(new_word)

    saying = " ".join(say)
    return saying


# Should be "ellohay owhay reaay ouyay"
print("Run 1")
print("Input: {}".format("hello how are you"))
print("Output: {}".format(pig_latin("hello how are you")),end="\n\n\n")

# Should be "rogrammingpay niay ythonpay siay unfay"
print("Run 2")
print("Input: {}".format("programming in python is fun"))
print("Output: {}".format(pig_latin("programming in python is fun")))
