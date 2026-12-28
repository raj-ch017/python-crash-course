"""
Exercise 4.24: Groups per user

A dictionary has groups as keys and lists of users as values. Turn it around:
for each user, list the groups they belong to.
"""

def groups_per_user(group_dictionary):
    user_groups = {}
    for group in group_dictionary.keys():
        for user in group_dictionary[group]:
            if user in user_groups:
                user_groups[user].append(group)
            else:
                user_groups[user] = [group]
    return user_groups

print(groups_per_user({"local": ["admin", "userA"],
                       "public":  ["admin", "userB"],
                       "administrator": ["admin"] }))
