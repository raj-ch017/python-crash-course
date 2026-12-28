"""
Exercise 4.2: Replace the ending

Replace a piece of text with another, but only if the sentence ends with it.
Earlier occurrences stay as they are, and capital letters matter.
"""

def replace_ending(sentence, old, new):

    """
    Parameters:
        sentence (str): The input sentence
        old (str): the string to be replaced
        new (str): the string that replaces the old string

    Returns:
        str: the modified sentence with old string
        replaced by new string. if old is found at the
        end of the sentence. Otherwise, returns the
        original sentence.
    """

    # Checking if the old string is at the end of the sentence
    if sentence.endswith(old):

        i = len(sentence) - len(old)
        new_sentence = sentence[:i] + new
        return new_sentence


    return sentence


# Should display "It's raining cats and dogs"
print(replace_ending("It's raining cats and cats", "cats", "dogs"),end="\n\n")

# Should display "She sells seashells by the seashore"
print(replace_ending("She sells seashells by the seashore", "seashells", "donuts"),end="\n\n")

# Should display "The weather is nice in May"
print(replace_ending("The weather is nice in May", "may", "april"),end="\n\n")

# Should display "The weather is nice in April"
print(replace_ending("The weather is nice in May", "May", "April"),end="\n\n")
