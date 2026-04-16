def is_strong(password):
    return len(password) >= 8 and any(c.isdigit() for c in password)


def test_password():
    assert is_strong("abc") == False
    assert is_strong("abcdefgh") == False
    assert is_strong("abc123") == False
    assert is_strong("abcd1234") == True