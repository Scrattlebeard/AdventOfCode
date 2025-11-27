"""Example Advent of Code Solution

This demonstrates the framework's features:
- DSL-like setup API
- Type-safe parsing
- Automatic timing
- Testing utilities
"""

from pathlib import Path
import sys

# Add parent directory to path to import lib
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from lib import Challenge, setup
from lib.input_utils import as_list_of_ints


def setup_challenge() -> Challenge[list[int]]:
    """Setup the challenge with a simple parser"""
    return setup(lambda c: (
        c
        .day(1)
        .year(2024)
        .parser(parse_input)
        .part_one(part_one)
        .part_two(part_two)
    ))


def parse_input(path: Path) -> list[int]:
    """Parse input file into a list of integers"""
    return [int(line) for line in path.read_text().strip().splitlines()]


def part_one(numbers: list[int]) -> str:
    """Example: Sum all numbers"""
    return str(sum(numbers))


def part_two(numbers: list[int]) -> str:
    """Example: Count numbers greater than 5"""
    return str(sum(1 for n in numbers if n > 5))


if __name__ == "__main__":
    setup_challenge().solve()
