from seasons import time_in_minutes
from datetime import date, timedelta
import pytest


def test_time_in_minutes():
    one_year_ago = str(date.today() - timedelta(days=365))
    assert (
            time_in_minutes(one_year_ago)
            == "Five hundred twenty-five thousand, six hundred minutes"
        ) or (
            time_in_minutes(one_year_ago)
            == "Five hundred twenty-seven thousand forty minutes"
        )

def test_invalid_date():
    with pytest.raises(ValueError):
        time_in_minutes("21 April, 2006")
    with pytest.raises(ValueError):
        time_in_minutes("12/01/2008")
    with pytest.raises(ValueError):
        time_in_minutes("2008/01/12")
    with pytest.raises(ValueError):
        time_in_minutes("21-01-1999")
