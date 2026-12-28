"""
Exercise 4.15: Miles to kilometers, formatted

Return a sentence such as "12 miles equals 19.2 km", with one decimal place for
the kilometers.
"""

def convert_distance(miles):
    km = miles * 1.6
    result = "{} miles equals {:.1f} km".format(miles,km)
    return result


# Should be: 12 miles equals 19.2 km
print("Run 1")
print(convert_distance(12),end="\n\n")


# Should be: 5.5 miles equals 8.8 km
print("Run 2")
print(convert_distance(5.5),end="\n\n")


# Should be: 11 miles equals 17.6 km
print("Run 3")
print(convert_distance(11),end="\n\n")
