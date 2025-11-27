"""2D Point class with operations"""

from dataclasses import dataclass
from typing import Set
from .direction import CardinalDirection


@dataclass(frozen=True)
class Point:
    """A point in 2D space"""
    x: int
    y: int

    def __add__(self, other: 'Point') -> 'Point':
        """Add two points"""
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: 'Point') -> 'Point':
        """Subtract two points"""
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: int) -> 'Point':
        """Multiply point by scalar"""
        return Point(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar: int) -> 'Point':
        """Multiply point by scalar (reversed)"""
        return self * scalar

    def cardinal_direction_to(self, other: 'Point') -> CardinalDirection:
        """Get the cardinal direction from this point to another"""
        delta = other - self

        if delta.x == 0 and delta.y < 0:
            return CardinalDirection.NORTH
        elif delta.x == 0 and delta.y > 0:
            return CardinalDirection.SOUTH
        elif delta.x > 0 and delta.y == 0:
            return CardinalDirection.EAST
        elif delta.x < 0 and delta.y == 0:
            return CardinalDirection.WEST
        else:
            raise ValueError(f"Points are not cardinally aligned: {self} -> {other}")

    def get_adjacent_points(self, diagonals: bool = False) -> Set['Point']:
        """Get adjacent points"""
        points = {
            Point(self.x + 1, self.y),
            Point(self.x - 1, self.y),
            Point(self.x, self.y + 1),
            Point(self.x, self.y - 1),
        }

        if diagonals:
            points.update({
                Point(self.x + 1, self.y + 1),
                Point(self.x + 1, self.y - 1),
                Point(self.x - 1, self.y + 1),
                Point(self.x - 1, self.y - 1),
            })

        return points

    def manhattan_distance(self, other: 'Point') -> int:
        """Calculate Manhattan distance to another point"""
        return abs(self.x - other.x) + abs(self.y - other.y)
