# content of test_sample.py
import pytest
def f():
    return 3


def test_function():
    assert f() == 3