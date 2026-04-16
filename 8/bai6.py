from datetime import datetime
from unittest.mock import patch

def is_weekend():
    today = datetime.now().weekday()
    return today >= 5


def test_is_weekend():
    with patch("datetime.datetime") as mock_date:
        mock_date.now.return_value.weekday.return_value = 4
        assert is_weekend() == False

        mock_date.now.return_value.weekday.return_value = 5
        assert is_weekend() == True