"""
Exercise 4.21: Every other element

Return a new list with every other element of a list, starting with the first.
"""

def skip_elements(elements):
    new_list = []
    if len(elements) == 0:
        return new_list
    i = len(elements)
    for x in range(i):
        if x%2 == 0:
            y = elements[x]
            new_list.append(y)
    return new_list

print(skip_elements(["a","b","c","d","e","f","g"]))
