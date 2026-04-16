def clean_input(s):
    return s.strip().lower().replace(" ", "_")


def test_clean_input():
    assert clean_input("  Hello World  ") == "hello_world"
    assert clean_input("Python TEST") == "python_test"
    assert clean_input("  A   B  ") == "a___b"