"""
Exercise 4.22: Car prices

Print each car in a dictionary together with its price.
"""

def car_listing(car_prices):
    car_names = list(car_prices.keys())
    for names in car_names:
        b = car_prices[names]
        print("{} costs ${}".format(names,b))

car_listing({"Kia Soul":19000, "Lamborghini Diablo":55000, "Ford Fiesta":13000, "Toyota Prius":24000})
