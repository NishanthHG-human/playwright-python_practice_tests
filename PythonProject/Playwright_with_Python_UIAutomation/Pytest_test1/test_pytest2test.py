import pytest


@pytest.fixture(scope = "module")
def third_preSetup():
    print("This is second module pre setup")

def test_third_testcase():
    print("This is third test case")

def test_fourth_testcase(global_preSetup):
    print("This is fourth test case")