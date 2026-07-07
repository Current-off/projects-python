import pytest

from test import add, divide, modulus, multiply, power, root, subtract


def test_add_integers():
    assert add(1, 2) == 3


def test_add_floats():
    assert add(1.5, 2.5) == 4.0


def test_add_negative():
    assert add(-1, 1) == 0


def test_multiply():
    assert multiply(3, 4) == 12


def test_subtract():
    assert subtract(10, 3) == 7


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_by_zero():
    with pytest.raises(ValueError, match="除数不能为 0"):
        divide(10, 0)


def test_modulus():
    assert modulus(10, 3) == 1


def test_power():
    assert power(2, 3) == 8


def test_root():
    assert root(8, 3) == pytest.approx(2.0)
