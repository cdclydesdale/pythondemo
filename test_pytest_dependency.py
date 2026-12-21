import pytest, pytest_dependency

@pytest.mark.skip(reason="Skipping so that we can execute the remainder of the tests in parallel")
@pytest.mark.dependency(name="user_login")
def test_user_login():
    print("Testing user login functionality")

@pytest.mark.skip(reason="Skipping so that we can execute the remainder of the tests in parallel")
@pytest.mark.portal
@pytest.mark.dependency(depends=["user_login"])
def test_portal_page():
    print("Testing portal page functionality")    