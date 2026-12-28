"""
Exercise 4.18: Expand contractions

Replace "I'm" with "I am" and "haven't" with "have not" in a sentence, and print
it in lowercase.
"""

def removing_stuff(sentence):
    take1 = sentence.lower()
    take2 = take1.replace("i'm","i am")
    take2 = take2.replace("haven't","have not")
    print(take2)

removing_stuff("How are you? Sorry I haven't called!")
removing_stuff("I'm sorry I haven't called!")
