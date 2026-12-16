from calculator.ops import add, apply_discount, multiply


def test_add():
    assert add(2, 3) == 5


def test_multiply():
    assert multiply(3, 4) == 12


def test_apply_discount():
    assert apply_discount(200, 10) == 180
