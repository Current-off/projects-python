import importlib
import inspect

import pytest

from test import add, divide, modulus, multiply, power, root, subtract


def test_module_docstring():
    module = importlib.import_module("test")
    assert module.__doc__ is not None
    assert "数学工具模块" in module.__doc__


def test_module_docstring_describes_operations():
    module = importlib.import_module("test")
    assert "加减乘除" in module.__doc__


def test_module_all_exports():
    module = importlib.import_module("test")
    assert set(module.__all__) == {
        "add",
        "multiply",
        "subtract",
        "divide",
        "modulus",
        "power",
        "root",
    }


def test_function_docstrings():
    for func in (add, multiply, subtract, divide, modulus, power, root):
        assert func.__doc__ is not None
        assert len(func.__doc__.strip()) > 0


def test_add_integers():
    assert add(1, 2) == 3


def test_add_floats():
    assert add(1.5, 2.5) == 4.0


def test_add_negative():
    assert add(-1, 1) == 0


def test_add_both_negative():
    assert add(-2, -3) == -5


def test_add_zero_operands():
    assert add(0, 0) == 0


def test_add_mixed_types():
    assert add(1, 2.5) == 3.5


def test_multiply():
    assert multiply(3, 4) == 12


def test_multiply_floats():
    assert multiply(2.5, 4) == 10.0


def test_multiply_mixed_types():
    assert multiply(2, 2.5) == 5.0


def test_multiply_by_zero():
    assert multiply(5, 0) == 0


def test_multiply_negative():
    assert multiply(-3, 4) == -12


def test_multiply_both_negative():
    assert multiply(-3, -4) == 12


def test_subtract():
    assert subtract(10, 3) == 7


def test_subtract_floats():
    assert subtract(5.5, 2.2) == pytest.approx(3.3)


def test_subtract_mixed_types():
    assert subtract(5.5, 2) == 3.5


def test_subtract_negative_result():
    assert subtract(3, 10) == -7


def test_subtract_negative_operands():
    assert subtract(-5, -3) == -2


def test_subtract_zero():
    assert subtract(5, 0) == 5


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_zero_dividend():
    assert divide(0, 5) == 0.0


def test_divide_floats():
    assert divide(7, 2) == 3.5


def test_divide_negative():
    assert divide(-10, 2) == -5.0


def test_divide_negative_by_negative():
    assert divide(-10, -2) == 5.0


def test_divide_by_zero():
    with pytest.raises(ValueError, match="除数不能为 0"):
        divide(10, 0)


def test_divide_by_float_zero():
    with pytest.raises(ValueError, match="除数不能为 0"):
        divide(10, 0.0)


def test_divide_by_negative_zero():
    with pytest.raises(ValueError, match="除数不能为 0"):
        divide(10, -0.0)


def test_modulus():
    assert modulus(10, 3) == 1


def test_modulus_negative():
    assert modulus(-10, 3) == 2


def test_modulus_negative_divisor():
    assert modulus(10, -3) == -2


def test_modulus_both_negative():
    assert modulus(-10, -3) == -1


def test_modulus_float():
    assert modulus(10.5, 3) == pytest.approx(1.5)


def test_modulus_by_zero():
    with pytest.raises(ZeroDivisionError):
        modulus(10, 0)


def test_modulus_by_float_zero():
    with pytest.raises(ZeroDivisionError):
        modulus(10, 0.0)


def test_power():
    assert power(2, 3) == 8


def test_power_fractional_exponent():
    assert power(4, 0.5) == pytest.approx(2.0)


def test_power_zero_exponent():
    assert power(5, 0) == 1


def test_power_zero_base_positive_exponent():
    assert power(0, 2) == 0


def test_power_negative_exponent():
    assert power(2, -1) == pytest.approx(0.5)


def test_power_zero_base_zero_exponent():
    assert power(0, 0) == 1


def test_power_zero_base_negative_exponent():
    with pytest.raises(ZeroDivisionError):
        power(0, -1)


def test_power_negative_base_even_exponent():
    assert power(-2, 2) == 4


def test_power_negative_base_odd_exponent():
    assert power(-2, 3) == -8


def test_power_base_one():
    assert power(1, 100) == 1


def test_root():
    assert root(8, 3) == pytest.approx(2.0)


def test_root_square():
    assert root(9, 2) == pytest.approx(3.0)


def test_root_zero_radicand():
    assert root(0, 2) == 0.0


def test_root_one_degree():
    assert root(7, 1) == pytest.approx(7.0)


def test_root_zero_degree():
    with pytest.raises(ZeroDivisionError):
        root(8, 0)


def test_root_negative_radicand_returns_complex():
    result = root(-8, 3)
    assert isinstance(result, complex)
    assert result == pytest.approx(1.0 + 1.7320508075688772j)


def test_divide_type_hints_return_float():
    hints = inspect.signature(divide).return_annotation
    assert hints is float


def test_public_functions_have_type_hints():
    module = importlib.import_module("test")
    for name in module.__all__:
        func = getattr(module, name)
        signature = inspect.signature(func)
        assert signature.return_annotation is not inspect.Signature.empty
        for param in signature.parameters.values():
            assert param.annotation is not inspect.Parameter.empty
