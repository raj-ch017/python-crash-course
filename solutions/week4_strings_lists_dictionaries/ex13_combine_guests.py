"""
Exercise 4.13: Combine two guest lists

Rory and Taylor each have a dictionary of guests and how many people they bring.
Combine the two. If a name is in both, use the number from Rory.
"""

def combine_guests(guests1,guests2):
    """
    Parameters:
        guests1 (dict): A dictionary with names of guests as keys and the
                              number of guests each friend is bringing as values
        guests2 (dict): A dictionary with names of guests as keys and the
                            number of guests each friend is bringing as values

    Returns:
        A dictionary with each friend listed only once, with guests1
        taking precedence, if a name is included in both dictionaries
    """

    # guests1 represents Rory's list
    # guests2 represents Taylor's list

    final_dict = {}
    r_guestlist = list(guests1.keys())
    t_guestlist = list(guests2.keys())
    actual_guestlist = r_guestlist + t_guestlist

    for names in actual_guestlist:

        if names in guests1:
            peeps_they_bring = guests1[names]
            final_dict[names] = peeps_they_bring

        elif names in guests2:
            peeps_they_bring = guests2[names]
            final_dict[names] = peeps_they_bring

        if names in t_guestlist and names in r_guestlist:
            b = guests1[names]
            final_dict[names] = b

    return final_dict


Rorys_guests = { "Adam":2, "Brenda":3, "David":1, "Jose":3, "Charlotte":2, "Terry":1, "Robert":4}
Taylors_guests = { "David":4, "Nancy":1, "Robert":2, "Adam":1, "Samantha":3, "Chris":5}

print("Rory's Guest List: {}".format(Rorys_guests))
print("Taylor's Guest List: {}".format(Taylors_guests),end="\n\n\n")

print("Run 1")
print(combine_guests(Rorys_guests, Taylors_guests))
