def calc_rental_fee(dvds, premium):
    total = 0

    for price in dvds:
        total += price

    if total > 10:
        total = total * 0.8
    elif total > 5:
        total = total * 0.9

    if premium == "Yes":
        total = total * 0.9

    return total