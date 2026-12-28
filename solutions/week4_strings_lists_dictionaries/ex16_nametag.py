"""
Exercise 4.16: Name tag

Return a first name followed by the first letter of the last name, such as
"Jane S."
"""

def nametag(first_name, last_name):
    x = last_name[0]
    return("{} {}.".format(first_name,x))


# Should display "Jane S."
print("Run 1")
print(nametag("Jane", "Smith"),end="\n\n")


# Should display "Francesco R."
print("Run 2")
print(nametag("Francesco", "Rinaldi"),end="\n\n")


# Should display "Jean-Luc G."
print("Run 3")
print(nametag("Jean-Luc", "Grand-Pierre"),end="\n\n")
