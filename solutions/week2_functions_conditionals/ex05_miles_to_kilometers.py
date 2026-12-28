"""
Exercise 2.5: Miles to kilometers

Write a function that converts miles to kilometers (1 mile is about 1.6 km). Use
it to print the length of a 21-mile trip, and of the round trip.
"""

def convert_distance(miles):
    """
    Converts  a distance given in miles to kilometers.

    Parameter:
        miles (float): A distance in miles

    Returns:
        float: The distance in kilometers
    """
    return miles * 1.6

my_trip_miles = 21



my_trip_km = convert_distance(my_trip_miles)

print("The distance in kilometers is " + str(my_trip_km))

total_km = 2 * my_trip_km
print("The round-trip distance in kilometers is " + str(total_km))
