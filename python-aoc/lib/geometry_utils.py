"""Geometry utilities"""

from typing import Tuple


def is_within_square(
    point: Tuple[int, int],
    square: Tuple[Tuple[int, int], Tuple[int, int]]
) -> bool:
    """
    Check if a point is within a square defined by two corners

    Args:
        point: (x, y) coordinates
        square: ((x1, y1), (x2, y2)) - two opposite corners

    Returns:
        True if point is within the square
    """
    x, y = point
    (x1, y1), (x2, y2) = square

    min_x = min(x1, x2)
    max_x = max(x1, x2)
    min_y = min(y1, y2)
    max_y = max(y1, y2)

    return min_x <= x <= max_x and min_y <= y <= max_y
