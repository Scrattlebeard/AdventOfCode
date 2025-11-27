"""3D Point classes"""

from dataclasses import dataclass
from typing import Set
import math


@dataclass(frozen=True)
class Point:
    """A point in 3D space (integer coordinates)"""
    x: int
    y: int
    z: int

    def __add__(self, other: 'Point') -> 'Point':
        """Add two points"""
        return Point(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: 'Point') -> 'Point':
        """Subtract two points"""
        return Point(self.x - other.x, self.y - other.y, self.z - other.z)

    def distance_to(self, other: 'Point') -> float:
        """Calculate Euclidean distance to another point"""
        dx = self.x - other.x
        dy = self.y - other.y
        dz = self.z - other.z
        return math.sqrt(dx * dx + dy * dy + dz * dz)

    def manhattan_distance(self, other: 'Point') -> int:
        """Calculate Manhattan distance to another point"""
        return abs(self.x - other.x) + abs(self.y - other.y) + abs(self.z - other.z)

    def get_neighbours(self) -> Set['Point']:
        """Get all 6 adjacent neighbors"""
        return {
            Point(self.x + 1, self.y, self.z),
            Point(self.x - 1, self.y, self.z),
            Point(self.x, self.y + 1, self.z),
            Point(self.x, self.y - 1, self.z),
            Point(self.x, self.y, self.z + 1),
            Point(self.x, self.y, self.z - 1),
        }

    def move_z(self, n: int) -> 'Point':
        """Move along the z-axis"""
        return Point(self.x, self.y, self.z + n)


@dataclass(frozen=True)
class LongPoint:
    """A point in 3D space (long integer coordinates)"""
    x: int
    y: int
    z: int

    def __add__(self, other: 'LongPoint') -> 'LongPoint':
        """Add two points"""
        return LongPoint(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: 'LongPoint') -> 'LongPoint':
        """Subtract two points"""
        return LongPoint(self.x - other.x, self.y - other.y, self.z - other.z)

    def distance_to(self, other: 'LongPoint') -> float:
        """Calculate Euclidean distance to another point"""
        dx = self.x - other.x
        dy = self.y - other.y
        dz = self.z - other.z
        return math.sqrt(dx * dx + dy * dy + dz * dz)

    def manhattan_distance(self, other: 'LongPoint') -> int:
        """Calculate Manhattan distance to another point"""
        return abs(self.x - other.x) + abs(self.y - other.y) + abs(self.z - other.z)

    def get_neighbours(self) -> Set['LongPoint']:
        """Get all 6 adjacent neighbors"""
        return {
            LongPoint(self.x + 1, self.y, self.z),
            LongPoint(self.x - 1, self.y, self.z),
            LongPoint(self.x, self.y + 1, self.z),
            LongPoint(self.x, self.y - 1, self.z),
            LongPoint(self.x, self.y, self.z + 1),
            LongPoint(self.x, self.y, self.z - 1),
        }

    def move_z(self, n: int) -> 'LongPoint':
        """Move along the z-axis"""
        return LongPoint(self.x, self.y, self.z + n)
