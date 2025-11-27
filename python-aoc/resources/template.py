"""Advent of Code {year} - Day {day}"""

from pathlib import Path
import sys

# Add parent directory to path to import lib
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from lib import Challenge, setup


def setup_challenge() -> Challenge[list[str]]:
    """Setup the challenge"""
    return setup(lambda challenge: (
        challenge
        .day({day})
        .year({year})
        .parser(lambda p: p.read_text().strip().splitlines())
        .part_one(part_one)
        .part_two(part_two)
    ))


def part_one(data: list[str]) -> str | None:
    """Solve part one"""
    return None


def part_two(data: list[str]) -> str | None:
    """Solve part two"""
    return None


if __name__ == "__main__":
    setup_challenge().solve()
