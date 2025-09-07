import pytest


@pytest.fixture(scope = "module")
def first_preSetup():
    print("This is first module pre setup")
    return "Pass"
@pytest.fixture(scope = "function")
def second_preSetup():
    print("This is second function pre setup")
    yield
    print("This is tear down process")

@pytest.mark.smoke
def test_first_testcase(first_preSetup, second_preSetup):
    print("This is first test case")
    assert first_preSetup == "Pass"


def test_second_testcase(second_preSetup):
    print("This is second test case")