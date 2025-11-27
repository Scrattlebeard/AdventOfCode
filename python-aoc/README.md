# Advent of Code - Python Framework

A Python framework for solving Advent of Code challenges with an ergonomic DSL-like API, automatic input management, comprehensive utilities, and testing support.

## Features

- 🎯 **DSL-like API** - Clean, readable solution definitions using a fluent builder pattern
- ⚡ **Automatic Timing** - Built-in timing for parsing and solving phases
- 📥 **Input Management** - Automatic input downloading and caching
- 🧪 **Testing Utilities** - Fluent API for testing solutions with example and actual inputs
- 📋 **Clipboard Integration** - Auto-copy results to clipboard (optional)
- 🛠️ **Rich Utility Library** - Extensive utilities for common AoC patterns:
  - 2D/3D geometry and grid operations
  - Graph algorithms (Dijkstra, BFS, etc.)
  - Range operations
  - Math utilities (GCD, LCM, etc.)
  - String and input parsing helpers

## Quick Start

### Installation

```bash
cd python-aoc
pip install -r requirements.txt
```

### Setup a New Challenge

```bash
# Create a new solution for year 2024, day 1
python -m lib.setup_challenge 2024 1
```

This creates:
- `solutions/aoc2024/day1/day1_solver.py` - Your solution file
- `solutions/aoc2024/day1/example.txt` - For example inputs
- `solutions/aoc2024/day1/input.txt` - Auto-downloaded when you run the solver

### Configure Session Cookie

To enable automatic input downloading, create a session cookie file:

```bash
# Create the resources directory
mkdir -p resources

# Add your AoC session cookie
echo "your_session_cookie_here" > resources/session
```

Get your session cookie from your browser after logging into [Advent of Code](https://adventofcode.com).

## Writing Solutions

### Basic Structure

```python
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from lib import Challenge, setup


def setup_challenge() -> Challenge[list[str]]:
    """Setup the challenge"""
    return setup(lambda c: (
        c
        .day(1)
        .year(2024)
        .parser(parse_input)
        .part_one(part_one)
        .part_two(part_two)
    ))


def parse_input(path: Path) -> list[str]:
    """Parse the input file"""
    return path.read_text().strip().splitlines()


def part_one(data: list[str]) -> str:
    """Solve part one"""
    # Your solution here
    return str(result)


def part_two(data: list[str]) -> str:
    """Solve part two"""
    # Your solution here
    return str(result)


if __name__ == "__main__":
    setup_challenge().solve()
```

### Type Safety

The framework uses Python's type system to ensure type safety:

```python
# Parse to a custom type
from dataclasses import dataclass

@dataclass
class Grid:
    cells: list[list[str]]
    width: int
    height: int


def setup_challenge() -> Challenge[Grid]:
    return setup(lambda c: (
        c
        .day(1)
        .year(2024)
        .parser(parse_grid)  # Returns Grid
        .part_one(solve_part_one)  # Takes Grid
        .part_two(solve_part_two)  # Takes Grid
    ))


def parse_grid(path: Path) -> Grid:
    lines = path.read_text().strip().splitlines()
    cells = [list(line) for line in lines]
    return Grid(cells, len(lines[0]), len(lines))


def solve_part_one(grid: Grid) -> str:
    # grid is fully typed!
    return str(grid.width * grid.height)
```

### Using Different Inputs

```python
# Use example input
setup_challenge().with_input("example.txt").solve()

# Use custom input
setup_challenge().with_input("custom_test.txt").solve()
```

## Testing

### Writing Tests

```python
from lib.test_utils import test_challenge
from solutions.aoc2024.day1.day1_solver import setup_challenge


def test_day1():
    """Test day 1 solution"""
    # Test with example input
    test_challenge(setup_challenge()) \
        .with_example_input() \
        .has_part_one_result(142) \
        .has_part_two_result(281)

    # Test with actual input
    test_challenge(setup_challenge()) \
        .with_default_input() \
        .has_part_one_result(54601) \
        .has_part_two_result(54078)
```

### Running Tests

```bash
# Run with pytest
pytest tests/

# Run a specific test file
python tests/test_example.py
```

## Utility Library

### 2D Grid Utilities

```python
from lib.two_dimensional import Point, Line, CardinalDirection
from lib.two_dimensional_utils import *

# Points
p1 = Point(0, 0)
p2 = Point(3, 4)
distance = p1.manhattan_distance(p2)  # 7

# Directions
direction = CardinalDirection.NORTH
new_dir = direction.turn(RelativeDirection.RIGHT)  # EAST
delta = direction.movement_delta()  # (-1, 0)

# Grid operations
grid = [['.' for _ in range(10)] for _ in range(10)]
neighbors = get_neighbours(grid, 5, 5, diagonals=False)
positions = find_positions_of(grid, '#')
```

### 3D Utilities

```python
from lib.three_dimensional import Point, Cube

# 3D Points
p1 = Point(0, 0, 0)
p2 = Point(3, 4, 5)
distance = p1.distance_to(p2)

# Cubes (for volume operations)
cube1 = Cube(range(0, 10), range(0, 10), range(0, 10))
cube2 = Cube(range(5, 15), range(5, 15), range(5, 15))

if cube1.intersects(cube2):
    intersection = cube1.intersect(cube2)
    remaining = cube1 - cube2  # List of non-overlapping cubes
```

### Graph Algorithms

```python
from lib.graph import Graph, UnitValueGraph

# Weighted graph
graph = Graph(connections={
    'A': [('B', 5), ('C', 3)],
    'B': [('D', 2)],
    'C': [('D', 7)],
    'D': []
})

# Find shortest path
distance = graph.shortest_distance_from_to('A', 'D')  # 7

# Unweighted graph (all edges = 1)
graph = UnitValueGraph(connections={
    'A': {'B', 'C'},
    'B': {'D'},
    'C': {'D'},
    'D': set()
})
```

### Math Utilities

```python
from lib.math_utils import gcd, lcm, lcm_of_list

# GCD and LCM
result = gcd(48, 18)  # 6
result = lcm(12, 18)  # 36
result = lcm_of_list([4, 6, 8])  # 24
```

### Range Utilities

```python
from lib.range_utils import *

# Range operations
r1 = range(0, 10)
r2 = range(5, 15)

if ranges_intersect(r1, r2):
    intersection = range_intersection(r1, r2)  # range(5, 10)
    diff = range_difference(r1, r2)  # [range(0, 5)]

# Parse ranges
r = range_from_string("1..10")  # range(1, 11)
```

### Input Parsing

```python
from lib.input_utils import *

# Group by empty lines
groups = get_strings_grouped_by_empty_line(content)

# Convert to 2D grid
lines = ["###", "#.#", "###"]
grid = get_2d_array_of_columns(lines)  # [['#','#','#'], ['#','.','#'], ...]

# Parse digits
digit_grid = read_strings_as_digits(["123", "456"])  # [[1,2,3], [4,5,6]]

# Parse numbers
numbers = as_list_of_ints("1 2 3 4 5")  # [1, 2, 3, 4, 5]
```

## Project Structure

```
python-aoc/
├── lib/                      # Framework code
│   ├── challenge.py          # Core challenge framework
│   ├── input_downloader.py   # Automatic input management
│   ├── setup_challenge.py    # Setup utility
│   ├── test_utils.py         # Testing utilities
│   ├── two_dimensional/      # 2D geometry
│   ├── three_dimensional/    # 3D geometry
│   ├── graph/                # Graph algorithms
│   └── *_utils.py           # Various utilities
├── solutions/                # Your solutions
│   ├── examples/            # Example solutions
│   └── aoc{year}/           # Solutions by year
│       └── day{n}/          # Each day's solution
├── tests/                    # Test files
├── resources/                # Resources (templates, session)
└── requirements.txt          # Dependencies
```

## Running Solutions

```bash
# Run a specific day's solution
cd solutions/aoc2024/day1
python day1_solver.py

# Or from the root
python -m solutions.aoc2024.day1.day1_solver
```

## Examples

See `solutions/examples/simple_example/` for a complete working example with:
- Solution implementation
- Example and actual inputs
- Test suite

## License

This framework is part of the AdventOfCode repository and follows the same license.

## Acknowledgments

This Python framework was created to match the ergonomics of the Kotlin-based Advent of Code framework in this repository, providing Python developers with the same powerful and intuitive experience.
