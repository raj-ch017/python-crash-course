"""
Exercise 4.23: Wardrobe

A dictionary lists the colors available for each piece of clothing. Print every
combination.
"""

def wardrobe_choice(wardrobe):
    for items in wardrobe.keys():
        for choices in wardrobe[items]:
            print("The item {} is available in {} color".format(items,choices))

wardrobe_choice({"shirt":['black','red','white'], "jeans":["blue","black"]})
