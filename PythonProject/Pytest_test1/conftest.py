import pytest


@pytest.fixture(scope = "session")
def global_preSetup():
    print("This is first session pre setup")