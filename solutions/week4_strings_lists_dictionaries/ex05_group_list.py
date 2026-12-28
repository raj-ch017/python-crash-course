"""
Exercise 4.5: List a group

Return a group and its members as one string, such as "g: a, b, c".
"""

def group_list(group, users):
    """
    Returns a string with the format "group_name: member1, member2, ..."

    Parameters:
        group (str): The name of the group
        users (list): A list of members

    Returns:
        str: A string with the format "group_name: member1, member2, ..."
    """

    members = users
    member_list = []
    x = len(members)
    group_stat = group + ": "

    for y in range(x):
        j = members[y]
        member_list.append(j)

    out_str = ", ".join(member_list)
    final_list = group_stat + out_str
    return final_list


# Should be "Marketing: Mike, Karen, Jake, Tasha"
print("Run 1")
print("Output: {}".format(group_list("Marketing", ["Mike", "Karen", "Jake", "Tasha"])),end="\n\n")

# Should be "Engineering: Kim, Jay, Tom"
print("Run 2")
print(group_list("Engineering", ["Kim", "Jay", "Tom"]),end="\n\n")

# Should be "Users:"
print("Run 3")
print(group_list("Users", ""))
