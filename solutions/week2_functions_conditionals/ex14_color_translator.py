"""
Exercise 2.14: Color to hex code

Return the hex code for red, green or blue, and "unknown" for any other color.
"""

def color_translator(color):

    if color == "red":
        hex_color = "#ff0000"

    elif color == "green":
        hex_color = "#00ff00"

    elif color == "blue":
        hex_color = "#0000ff"

    else:
        hex_color = "unknown"

    return hex_color


# Should be #0000ff
print("Run 1")
print(color_translator("blue"),end="\n\n")

# Should be unknown
print("Run 2")
print(color_translator("yellow"),end="\n\n")

# Should be #ff0000
print("Run 3")
print(color_translator("red"),end="\n\n")


# Should be unknown
print("Run 4")
print(color_translator("black"),end="\n\n")

# Should be #00ff00
print("Run 5")
print(color_translator("green"),end="\n\n")

# Should be unknown
print("Run 6")
print(color_translator(""),end="\n\n")
