"""
Exercise 4.8: Email addresses

A dictionary has email domains as keys and lists of usernames as values. Return
a list with every full email address.
"""

def email_list(domains):

    """
    Parameters:
        domains (dict): A dictionary containing domain names as keys
                 and a list of users as values

    Returns:
        emails (list): A list of complete email addresses for all the
        users in the input dictionary

    """
    emails = []

    for domain in domains.keys():
        for user in domains[domain]:
            x = user + "@" + domain
            emails.append(x)
    return(emails)

print("Run 1")
print(email_list({"gmail.com": ["clark.kent", "diana.prince", "peter.parker"], "yahoo.com": ["barbara.gordon", "jean.grey"], "hotmail.com": ["bruce.wayne"]}))
