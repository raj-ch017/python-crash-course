"""
Exercise 4.6: Party guests

Each guest is a tuple with a name, an age and a profession. Print one sentence
about each guest.
"""

def guest_list(guests):

    """
    Parameters:
        guests: a list of tuples where each tuple contains the name,
        age, and profession of a guest.

    Returns:
        None
    """

    for i in range(len(guests)):

        name, age, profession = guests[i]
        print("{} is {} years old and works as {}".format(name,age,profession))

    return None


#Output should match:

#Ken is 30 years old and works as Chef
#Pat is 35 years old and works as Lawyer
#Amanda is 25 years old and works as Engineer

guest_list([('Ken', 30, "Chef"), ("Pat", 35, 'Lawyer'), ('Amanda', 25, "Engineer")])
