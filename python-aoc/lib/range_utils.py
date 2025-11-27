"""Range utilities and operations"""

from typing import List, Tuple


def range_size(r: range) -> int:
    """Get the size of a range"""
    return len(r)


def ranges_intersect(r1: range, r2: range) -> bool:
    """Check if two ranges intersect"""
    return r1.start < r2.stop and r2.start < r1.stop


def range_intersection(r1: range, r2: range) -> range:
    """Get the intersection of two ranges"""
    if not ranges_intersect(r1, r2):
        return range(0, 0)

    start = max(r1.start, r2.start)
    stop = min(r1.stop, r2.stop)
    return range(start, stop)


def range_difference(r1: range, r2: range) -> List[range]:
    """Subtract r2 from r1, returning list of remaining ranges"""
    if not ranges_intersect(r1, r2):
        return [r1]

    result = []

    # Part before intersection
    if r1.start < r2.start:
        result.append(range(r1.start, min(r1.stop, r2.start)))

    # Part after intersection
    if r1.stop > r2.stop:
        result.append(range(max(r1.start, r2.stop), r1.stop))

    return result


def range_from_string(s: str, separator: str = "..") -> range:
    """Parse a range from a string like '1..5' or '1-5'"""
    parts = s.split(separator)
    if len(parts) != 2:
        raise ValueError(f"Invalid range string: {s}")

    start = int(parts[0])
    # Add 1 to stop because range is exclusive
    stop = int(parts[1]) + 1
    return range(start, stop)


def range_start_at(r: range, n: int) -> range:
    """Create a new range starting at n"""
    return range(n, r.stop)


def range_stop_at(r: range, n: int) -> range:
    """Create a new range stopping at n"""
    return range(r.start, n)


def range_2d_intersection(
    r1: Tuple[range, range],
    r2: Tuple[range, range]
) -> Tuple[range, range]:
    """Get the intersection of two 2D ranges"""
    x_intersect = range_intersection(r1[0], r2[0])
    y_intersect = range_intersection(r1[1], r2[1])
    return (x_intersect, y_intersect)


def range_2d_difference(
    r1: Tuple[range, range],
    r2: Tuple[range, range]
) -> List[Tuple[range, range]]:
    """Subtract 2D range r2 from r1"""
    x1, y1 = r1
    x2, y2 = r2

    # If no intersection, return original
    if not ranges_intersect(x1, x2) or not ranges_intersect(y1, y2):
        return [r1]

    result = []
    x_intersect = range_intersection(x1, x2)
    y_intersect = range_intersection(y1, y2)

    # Left part
    if x1.start < x_intersect.start:
        result.append((range(x1.start, x_intersect.start), y1))

    # Right part
    if x1.stop > x_intersect.stop:
        result.append((range(x_intersect.stop, x1.stop), y1))

    # Bottom part (using intersected x range)
    if y1.start < y_intersect.start:
        result.append((x_intersect, range(y1.start, y_intersect.start)))

    # Top part (using intersected x range)
    if y1.stop > y_intersect.stop:
        result.append((x_intersect, range(y_intersect.stop, y1.stop)))

    return result
