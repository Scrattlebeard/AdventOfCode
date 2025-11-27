"""Input parsing utilities"""

from pathlib import Path
from typing import List, Tuple


def get_strings_grouped_by_empty_line(content: str) -> List[List[str]]:
    """Group lines by empty line separators"""
    groups = []
    current_group = []

    for line in content.splitlines():
        if line.strip() == "":
            if current_group:
                groups.append(current_group)
                current_group = []
        else:
            current_group.append(line)

    if current_group:
        groups.append(current_group)

    return groups


def get_2d_array_of_columns(lines: List[str]) -> List[List[str]]:
    """Convert lines to a 2D array indexed by [row][col]"""
    return [list(line) for line in lines]


def get_2d_array_with_padding(
    lines: List[str],
    height: int,
    width: int,
    padding: str
) -> List[List[str]]:
    """Get a 2D array with padding"""
    result = []

    for i in range(height):
        row = []
        for j in range(width):
            if i < len(lines) and j < len(lines[i]):
                row.append(lines[i][j])
            else:
                row.append(padding)
        result.append(row)

    return result


def read_strings_as_digits(lines: List[str]) -> List[List[int]]:
    """Convert each character in lines to a digit"""
    return [[int(c) for c in line] for line in lines]


def as_list_of_ints(s: str, separator: str = " ") -> List[int]:
    """Parse a string as a list of integers"""
    return [int(x) for x in s.split(separator) if x.strip()]


def as_list_of_longs(s: str, separator: str = " ") -> List[int]:
    """Parse a string as a list of long integers (same as ints in Python)"""
    return as_list_of_ints(s, separator)


def read_lines(path: Path) -> List[str]:
    """Read lines from a file"""
    return path.read_text().strip().splitlines()


def read_text(path: Path) -> str:
    """Read text from a file"""
    return path.read_text().strip()
