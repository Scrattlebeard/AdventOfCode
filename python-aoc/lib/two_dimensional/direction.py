"""Cardinal and relative directions for 2D navigation"""

from enum import Enum
from typing import Tuple


class RelativeDirection(Enum):
    """Relative directions for turning"""
    LEFT = "LEFT"
    RIGHT = "RIGHT"
    BACKWARD = "BACKWARD"


class CardinalDirection(Enum):
    """Cardinal directions with movement and rotation support"""
    EAST = "E"
    SOUTH = "S"
    WEST = "W"
    NORTH = "N"

    def turn(self, relative: RelativeDirection) -> 'CardinalDirection':
        """Turn in a relative direction"""
        directions = [CardinalDirection.NORTH, CardinalDirection.EAST,
                     CardinalDirection.SOUTH, CardinalDirection.WEST]
        current_idx = directions.index(self)

        if relative == RelativeDirection.RIGHT:
            return directions[(current_idx + 1) % 4]
        elif relative == RelativeDirection.LEFT:
            return directions[(current_idx - 1) % 4]
        elif relative == RelativeDirection.BACKWARD:
            return directions[(current_idx + 2) % 4]
        else:
            return self

    def opposite(self) -> 'CardinalDirection':
        """Get the opposite direction"""
        return self.turn(RelativeDirection.BACKWARD)

    def movement_delta(self) -> Tuple[int, int]:
        """Get the (row, col) delta for moving in this direction"""
        if self == CardinalDirection.NORTH:
            return (-1, 0)
        elif self == CardinalDirection.EAST:
            return (0, 1)
        elif self == CardinalDirection.SOUTH:
            return (1, 0)
        elif self == CardinalDirection.WEST:
            return (0, -1)
        raise ValueError(f"Unknown direction: {self}")

    @staticmethod
    def from_char(c: str) -> 'CardinalDirection':
        """Convert a character to a cardinal direction"""
        mapping = {
            '^': CardinalDirection.NORTH,
            'v': CardinalDirection.SOUTH,
            '<': CardinalDirection.WEST,
            '>': CardinalDirection.EAST,
            'N': CardinalDirection.NORTH,
            'S': CardinalDirection.SOUTH,
            'E': CardinalDirection.EAST,
            'W': CardinalDirection.WEST,
        }
        if c not in mapping:
            raise ValueError(f"Unknown direction character: {c}")
        return mapping[c]
