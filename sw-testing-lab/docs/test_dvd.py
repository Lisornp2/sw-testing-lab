from dvd import calc_rental_fee


def test_no_dvd():
    assert calc_rental_fee([], "No") == 0


def test_one_dvd_not_premium():
    assert calc_rental_fee([100], "No") == 80.0


def test_more_than_10_dvd_price():
    assert calc_rental_fee([11], "No") == 8.8


def test_more_than_5_dvd_price():
    assert calc_rental_fee([6], "No") == 5.4


def test_one_dvd_premium():
    assert calc_rental_fee([1], "Yes") == 0.9