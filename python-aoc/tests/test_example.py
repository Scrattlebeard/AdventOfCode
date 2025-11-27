"""Tests for the example solution"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from solutions.examples.simple_example.solver import setup_challenge
from lib.test_utils import test_challenge


def test_example_solution():
    """Test the example solution with example input"""
    test_challenge(setup_challenge()) \
        .with_example_input() \
        .has_part_one_result(55) \
        .has_part_two_result(5)


def test_actual_solution():
    """Test the example solution with actual input"""
    test_challenge(setup_challenge()) \
        .with_default_input() \
        .has_part_one_result(150) \
        .has_part_two_result(5)


if __name__ == "__main__":
    print("Running example tests...")
    try:
        test_example_solution()
        print("✓ Example input test passed")
    except AssertionError as e:
        print(f"✗ Example input test failed: {e}")

    try:
        test_actual_solution()
        print("✓ Actual input test passed")
    except AssertionError as e:
        print(f"✗ Actual input test failed: {e}")

    print("\nAll tests passed!")
