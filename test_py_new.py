import sys

import allure
import pytest

@allure.tag("unit")
@pytest.mark.tryfirst
def test_val_str():
    assert "Clyde" in "Clyde Dsouza", "Expected 'Clyde' to be in 'Clyde Dsouza'"

@allure.tag("unit")
@pytest.mark.testing
def test_py():
    message = "Hello from test_py"
    print(message)
    assert message == "Hello from test_py"

@allure.tag("unit")
@pytest.mark.testing
def test_new():
    word = "Arsenal"
    sentense = "Arsenal is amazing!!"
    assert word in sentense   

@allure.tag("unit")
@pytest.mark.skipif(sys.version_info <= (3,10), reason="Requires Python 3.16 or higher")
def test_incr():   
    assert 1 + 1 == 2; 

@allure.tag("system")
@pytest.mark.system
def test_sys_major():
    assert sys.version_info.major == 3, f"Expected Python 3, but got {sys.version_info.major}"

@allure.tag("unit")
@pytest.mark.testing
@pytest.mark.parametrize("input,expected", [(1, 2), (2, 3), (3, 4)])
def test_increment(input,expected):
    assert input + 1 == expected, f"Expected {expected}, but got {input + 1}"

@allure.tag("smoke")
@pytest.mark.smoke
def test_smoke():
    assert 3 + 1 == 4    

@allure.tag("unit")
@pytest.mark.trylast
def test_check_equal():
    assert 5 == 5, "Expected 5 to be equal to 5"   