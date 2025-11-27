"""Mathematical utilities"""

import math
from typing import List
from functools import reduce


def gcd(a: int, b: int) -> int:
    """Calculate greatest common divisor"""
    return math.gcd(a, b)


def lcm(a: int, b: int) -> int:
    """Calculate least common multiple of two numbers"""
    return abs(a * b) // gcd(a, b)


def lcm_of_list(numbers: List[int]) -> int:
    """Calculate least common multiple of a list of numbers"""
    return reduce(lcm, numbers)
