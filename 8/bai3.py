class User:
    def __init__(self, username):
        self.username = username

    def is_admin(self):
        return self.username == "admin"


def test_user():
    assert User("admin").is_admin() == True
    assert User("guest").is_admin() == False
    assert User("user123").is_admin() == False