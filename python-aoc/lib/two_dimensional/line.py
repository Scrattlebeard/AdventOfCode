"""2D Line class"""

from dataclasses import dataclass
from typing import Iterator
from .point import Point


@dataclass(frozen=True)
class Line:
    """A line segment between two points"""
    start: Point
    end: Point

    def size(self) -> int:
        """Get the length of the line (Manhattan distance)"""
        return self.start.manhattan_distance(self.end) + 1

    def get_points(self) -> Iterator[Point]:
        """Get all points along the line"""
        delta = self.end - self.start

        # Normalize to unit steps
        if delta.x != 0:
            step_x = 1 if delta.x > 0 else -1
        else:
            step_x = 0

        if delta.y != 0:
            step_y = 1 if delta.y > 0 else -1
        else:
            step_y = 0

        current = self.start
        steps = max(abs(delta.x), abs(delta.y))

        for _ in range(steps + 1):
            yield current
            current = Point(current.x + step_x, current.y + step_y)
