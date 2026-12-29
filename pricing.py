import os


def get_price(amount):
    if os.getenv("PROMO_ON", "false") == "true":
        return round(amount * 0.9, 2)  # new: 10% discount
    return amount
