"""
Exercise 4.3: Rename the header files

Take a list of filenames and return a new list where every .hpp file has the
extension .h. Leave the other names unchanged.
"""

def change_filename(filenames):
    """
    Changes the file extension from '.hpp' to '.h'
    in the given list of filenames.

    Parameters:
        filenames (list): A list of filenames.

    Returns:
        list: A new list of filenames with
        the extension changed from '.hpp' to '.h'.
    """
    x = 0
    to_check = '.hpp'
    newfilenames = []

    for file in filenames:

        if to_check in file:
            x = file.split(".")
            y = x[0] + ".h"
            newfilenames.append(y)

        else:
            newfilenames.append(file)

    return newfilenames


filenames = ["program.c", "stdio.hpp", "sample.hpp", "a.out", "math.hpp", "hpp.out"]

# Should be ["program.c", "stdio.h", "sample.h", "a.out", "math.h", "hpp.out"]
print("Run 1")
print("Input list: {}".format(filenames))
print("Output list: {}".format(change_filename(filenames)))
