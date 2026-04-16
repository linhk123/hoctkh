def safe_divide(a, b):
    if b == 0:
        return None
    return a / b


def test_safe_divide():
    assert safe_divide(10, 2) == 5
    assert safe_divide(5, 0) == None
    assert safe_divide(-4, 2) == -2