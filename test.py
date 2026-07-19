"""数学工具模块。

提供常用的基本数学运算函数，包括加减乘除、取模、幂运算和开方等。
"""

__all__ = [
    "add",
    "multiply",
    "subtract",
    "divide",
    "modulus",
    "power",
    "root",
]


def add(a: int | float, b: int | float) -> int | float:
    """Return the sum of two numbers."""
    return a + b


def multiply(a: int | float, b: int | float) -> int | float:
    """Return the product of two numbers."""
    return a * b


def subtract(a: int | float, b: int | float) -> int | float:
    """Return the difference of two numbers."""
    return a - b


def divide(a: int | float, b: int | float) -> float:
    """Return the quotient of two numbers.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("除数不能为 0")
    return a / b


def modulus(a: int | float, b: int | float) -> int | float:
    """Return the remainder of a divided by b."""
    return a % b


def power(a: int | float, b: int | float) -> int | float:
    """Return a raised to the power of b."""
    return a ** b


def root(a: int | float, b: int | float) -> float:
    """Return the b-th root of a."""
    return a ** (1 / b)
