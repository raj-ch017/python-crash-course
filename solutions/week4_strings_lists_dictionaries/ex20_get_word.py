"""
Exercise 4.20: Pick a word

Return the nth word of a sentence, counting from 1. Return an empty string if
there is no such word.
"""

def get_word(sentence,n):
    if n > 0:
        words = sentence.split()
        if n <= len(words):
            return words[n-1]
    return("")

print(get_word("This is a lesson about lists",4))
