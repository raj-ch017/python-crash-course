"""
Exercise 4.11: Change an email domain

If an email address uses the old domain, return it with the new domain.
Otherwise, return it unchanged.
"""

def replace_domain(email,old_domain,new_domain):
    """
    Parameters:
        email (str): The email address to modify
        old_domain (str): The domain to replace in the email address
        new_domain (str): The new domain to replace the old domain with

    Returns:
        str: The modified email address with the new domain
    """

    if "@" + old_domain in email:
        index = email.index("@")
        new_email = email[:index] + "@" + new_domain
        return new_email

    return email


print("Run 1")
print(replace_domain("viktor_pal17@yahoo.com","yahoo.com","google.com"),end="\n\n")

print("Run 2")
print(replace_domain("jesse_roy@google.com","google.com","gmail.com"),end="\n\n")
