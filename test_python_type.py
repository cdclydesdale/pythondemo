import allure
import pytest

def check_bool() -> bool:
    return True

def check_str() -> str:
    return "Hello, World!"

def check_incr(x: int) -> int:
    return x + 1
@allure.tag("type_testing")
@pytest.mark.type_testing
def test_check_bool() -> None: #all pytests functions return none and we usually use assert statements to check the expected output of the function being tested
    assert check_bool() is True, "Expected check_bool() to return True"

@allure.tag("type_testing")
@pytest.mark.type_testing
def test_check_str() -> None:
    assert check_str() == "Hello, World!", "Expected check_str() to return 'Hello, World!'"

@allure.tag("type_testing")
@pytest.mark.type_testing
def test_check_incr() -> None:
    assert check_incr(5) == 6, "Expected check_incr(5) to return 6"    