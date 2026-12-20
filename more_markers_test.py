import allure
import pytest

@allure.tag("unit")
@pytest.mark.testing
def test_mark():
    assert "Chelsea" in "Chelsea Piers"