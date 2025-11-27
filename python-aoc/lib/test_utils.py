"""Testing utilities for Advent of Code solutions"""

from typing import TypeVar, Optional, Union
from .challenge import Challenge

T = TypeVar('T')


class ChallengeTest:
    """Fluent API for testing challenges"""

    def __init__(self, challenge: Challenge[T]):
        self.challenge = challenge
        self.current_challenge = challenge

    def with_default_input(self) -> 'ChallengeTest':
        """Use the default input.txt file"""
        self.current_challenge = self.challenge.with_input("input.txt")
        self.current_challenge.solve()
        return self

    def with_example_input(self) -> 'ChallengeTest':
        """Use the example.txt file"""
        self.current_challenge = self.challenge.with_input("example.txt")
        self.current_challenge.solve()
        return self

    def with_input(self, filename: str) -> 'ChallengeTest':
        """Use a specific input file"""
        self.current_challenge = self.challenge.with_input(filename)
        self.current_challenge.solve()
        return self

    def has_part_one_result(self, expected: Union[int, str]) -> 'ChallengeTest':
        """Assert that part one has the expected result"""
        actual = self.current_challenge.part_one_result

        if actual is None:
            raise AssertionError(f"Part one was not solved")

        expected_str = str(expected)

        if actual != expected_str:
            raise AssertionError(
                f"Part one result mismatch:\n"
                f"  Expected: {expected_str}\n"
                f"  Actual:   {actual}"
            )

        return self

    def has_part_two_result(self, expected: Union[int, str]) -> 'ChallengeTest':
        """Assert that part two has the expected result"""
        actual = self.current_challenge.part_two_result

        if actual is None:
            raise AssertionError(f"Part two was not solved")

        expected_str = str(expected)

        if actual != expected_str:
            raise AssertionError(
                f"Part two result mismatch:\n"
                f"  Expected: {expected_str}\n"
                f"  Actual:   {actual}"
            )

        return self


def test_challenge(challenge: Challenge[T]) -> ChallengeTest:
    """Create a test wrapper for a challenge"""
    return ChallengeTest(challenge)
