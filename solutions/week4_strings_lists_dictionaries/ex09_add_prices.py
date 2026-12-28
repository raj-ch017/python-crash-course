"""
Exercise 4.9: Grocery total

A dictionary holds the price of each item in a basket. Return the total, rounded
to two decimal places.
"""

def add_prices(basket):

    """
    Parameters:
        basket (dict): A dictionary containing the name of
        items as keys and their prices as values.

    Returns:
        The total price of all the items in the basket.
    """

    total = 0

    total = sum(list(basket.values()))

    return round(total,2)

groceries = {"bananas": 1.56, "apples": 2.50, "oranges": 0.99, "bread": 4.59,
"coffee": 6.99, "milk": 3.39, "eggs": 2.98, "cheese": 5.44}

# Should print 28.44
print("Run 1")
print(add_prices(groceries))
