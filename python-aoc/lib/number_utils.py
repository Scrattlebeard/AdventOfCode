"""Number utilities and extensions"""

import math


def wrap_at(value: int, limit: int) -> int:
    """Wrap a value at a limit (modulo operation)"""
    return value % limit


def int_pow(base: int, exponent: float) -> float:
    """Calculate power of an integer"""
    return math.pow(base, exponent)


def int_log(value: int, base: float) -> float:
    """Calculate logarithm of an integer"""
    return math.log(value, base)
