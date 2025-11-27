"""String utilities"""

from typing import Set, Tuple


def string_intersect(s1: str, s2: str) -> Set[str]:
    """Get the intersection of characters in two strings"""
    return set(s1) & set(s2)


def set_intersect_string(s: Set[str], string: str) -> Set[str]:
    """Intersect a set with a string"""
    return s & set(string)


def strings_intersect(s1: str, s2: str) -> bool:
    """Check if two strings have any common characters"""
    return bool(set(s1) & set(s2))


def string_to_pair(s: str, separator: str) -> Tuple[str, str]:
    """Split a string into a pair"""
    parts = s.split(separator, 1)
    if len(parts) != 2:
        raise ValueError(f"String does not contain separator '{separator}': {s}")
    return (parts[0], parts[1])
