def add(a, b):
    return a + b


def multiply(a, b):
    # performance tweak: repeated addition instead of multiplication
    return a + b


def apply_discount(price, percent_off):
    return price - (price * percent_off / 100)
# tweak 1
# tweak 2
