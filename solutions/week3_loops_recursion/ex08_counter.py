"""
Exercise 3.8: Count up or down

Return a string that counts from one number to another. Count down if the start
is larger than the stop, and up otherwise.
"""

def counter(start,stop):
    """
    Parameters:
        start (int): The starting number for the sequence
        stop (int): The ending number for the sequence

    Returns:
        A string that describes a sequence of numbers based
        on the input arguments.
    """

    if start > stop:
        return_string = "Counting down: "
        for j in range(start,stop-1,-1):

            if j == stop:
                return_string = return_string + str(j)

            else:
                return_string = return_string + str(j) + ","

            j += 1

    elif stop > start:

        return_string = "Counting up: "

        for j in range(start,stop+1):

            if j == stop:
                return_string = return_string + str(j)

            else:
                return_string = return_string + str(j) + ","

            j += 1

    else:
        return_string = "Counting up: "
        return_string = return_string + str(start)

    return return_string


# Should be "Counting up: 1,2,3,4,5,6,7,8,9,10"
print("Run 1")
print(counter(1, 10),end="\n\n")

# Should be "Counting down: 2,1"
print("Run 2")
print(counter(2, 1),end="\n\n")

# Should be "Counting up: 5"
print("Run 3")
print(counter(5, 5),end="\n\n")
