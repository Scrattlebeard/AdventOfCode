"""2D grid utilities and operations"""

from typing import TypeVar, List, Tuple, Callable, Optional, Collection
from .two_dimensional import CardinalDirection, Point

T = TypeVar('T')


def get_neighbour_coords(
    i: int,
    j: int,
    diagonals: bool = False
) -> List[Tuple[int, int]]:
    """Get neighboring coordinates"""
    neighbors = [
        (i - 1, j),  # North
        (i + 1, j),  # South
        (i, j - 1),  # West
        (i, j + 1),  # East
    ]

    if diagonals:
        neighbors.extend([
            (i - 1, j - 1),  # NW
            (i - 1, j + 1),  # NE
            (i + 1, j - 1),  # SW
            (i + 1, j + 1),  # SE
        ])

    return neighbors


def is_valid_coord(grid: List[List[T]], i: int, j: int) -> bool:
    """Check if coordinates are valid in the grid"""
    return 0 <= i < len(grid) and 0 <= j < len(grid[0])


def get_neighbours(
    grid: List[List[T]],
    i: int,
    j: int,
    diagonals: bool = False
) -> List[Tuple[Tuple[int, int], T]]:
    """Get neighboring cells with their values"""
    neighbors = []
    for ni, nj in get_neighbour_coords(i, j, diagonals):
        if is_valid_coord(grid, ni, nj):
            neighbors.append(((ni, nj), grid[ni][nj]))
    return neighbors


def get_neighbours_where(
    grid: List[List[T]],
    i: int,
    j: int,
    diagonals: bool,
    criteria: Callable[[T], bool]
) -> List[Tuple[Tuple[int, int], T]]:
    """Get neighboring cells that match criteria"""
    return [
        (pos, val) for pos, val in get_neighbours(grid, i, j, diagonals)
        if criteria(val)
    ]


def try_move(
    grid: List[List[T]],
    pos: Tuple[int, int],
    direction: CardinalDirection
) -> Tuple[Optional[T], Tuple[int, int]]:
    """Try to move in a direction, returns (value, new_pos)"""
    i, j = pos
    di, dj = direction.movement_delta()
    new_i, new_j = i + di, j + dj

    if is_valid_coord(grid, new_i, new_j):
        return grid[new_i][new_j], (new_i, new_j)
    return None, pos


def adjacent(pos: Tuple[int, int], direction: CardinalDirection) -> Tuple[int, int]:
    """Get the adjacent position in a direction"""
    i, j = pos
    di, dj = direction.movement_delta()
    return (i + di, j + dj)


def find_positions_of(grid: List[List[T]], target: T) -> List[Tuple[int, int]]:
    """Find all positions of a target value"""
    positions = []
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == target:
                positions.append((i, j))
    return positions


def draw_line(
    grid: List[List[T]],
    start: Tuple[int, int],
    end: Tuple[int, int],
    value: T
) -> None:
    """Draw a line on the grid"""
    from .two_dimensional import Line, Point

    line = Line(Point(start[0], start[1]), Point(end[0], end[1]))
    for point in line.get_points():
        if is_valid_coord(grid, point.x, point.y):
            grid[point.x][point.y] = value


def print_grid(grid: List[List[T]]) -> None:
    """Print the grid"""
    for row in grid:
        print(''.join(str(cell) for cell in row))


def tuple_add(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    """Add two tuples"""
    return (a[0] + b[0], a[1] + b[1])


def tuple_sub(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    """Subtract two tuples"""
    return (a[0] - b[0], a[1] - b[1])


def wrap_at(pos: Tuple[int, int], limits: Tuple[int, int]) -> Tuple[int, int]:
    """Wrap coordinates at limits"""
    return (pos[0] % limits[0], pos[1] % limits[1])
