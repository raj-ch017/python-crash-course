"""
Exercise 2.4: Book store order

A book has a cover price of 24.95, and the store gets a 40% discount on it.
Shipping costs 3 for the first copy and 0.75 for each extra copy. Print the
total cost of ordering a given number of copies.
"""

def book_store(copies):
    """
    Calculate the total cost of purchasing multiple copies of
    a book, including delivery charges.

    Parameters:
        copies (int): the number of copies being purchased

    Returns:
        None
    """

    cover_price = 24.95
    discount = 0.40 * cover_price   #calculates the discount based on the marked price
    sell_price = cover_price - discount #calculates the selling price, depending on the discount
    additional_copies = copies - 1  #the number of extra copies bought
    deli_charges = 3 + (additional_copies*0.75) #delivery charge calculation
    total = sell_price*copies + deli_charges   #calculates the total

    print(round(total, 2))

book_store(100)
