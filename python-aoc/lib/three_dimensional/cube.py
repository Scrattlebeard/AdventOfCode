"""3D Cube class for volume operations"""

from dataclasses import dataclass
from typing import Set, List
from .point import Point


@dataclass(frozen=True)
class Cube:
    """A 3D rectangular volume defined by ranges"""
    x_range: range
    y_range: range
    z_range: range

    def intersects(self, other: 'Cube') -> bool:
        """Check if this cube intersects with another"""
        return (
            self._ranges_overlap(self.x_range, other.x_range) and
            self._ranges_overlap(self.y_range, other.y_range) and
            self._ranges_overlap(self.z_range, other.z_range)
        )

    def intersect(self, other: 'Cube') -> 'Cube':
        """Get the intersection of two cubes"""
        if not self.intersects(other):
            return Cube(range(0, 0), range(0, 0), range(0, 0))

        x_start = max(self.x_range.start, other.x_range.start)
        x_stop = min(self.x_range.stop, other.x_range.stop)

        y_start = max(self.y_range.start, other.y_range.start)
        y_stop = min(self.y_range.stop, other.y_range.stop)

        z_start = max(self.z_range.start, other.z_range.start)
        z_stop = min(self.z_range.stop, other.z_range.stop)

        return Cube(
            range(x_start, x_stop),
            range(y_start, y_stop),
            range(z_start, z_stop)
        )

    def __sub__(self, other: 'Cube') -> List['Cube']:
        """Subtract another cube from this one, returning remaining cubes"""
        if not self.intersects(other):
            return [self]

        result = []
        intersection = self.intersect(other)

        # Split along X axis
        if self.x_range.start < intersection.x_range.start:
            result.append(Cube(
                range(self.x_range.start, intersection.x_range.start),
                self.y_range,
                self.z_range
            ))

        if intersection.x_range.stop < self.x_range.stop:
            result.append(Cube(
                range(intersection.x_range.stop, self.x_range.stop),
                self.y_range,
                self.z_range
            ))

        # Split along Y axis (using intersection X range)
        if self.y_range.start < intersection.y_range.start:
            result.append(Cube(
                intersection.x_range,
                range(self.y_range.start, intersection.y_range.start),
                self.z_range
            ))

        if intersection.y_range.stop < self.y_range.stop:
            result.append(Cube(
                intersection.x_range,
                range(intersection.y_range.stop, self.y_range.stop),
                self.z_range
            ))

        # Split along Z axis (using intersection X and Y ranges)
        if self.z_range.start < intersection.z_range.start:
            result.append(Cube(
                intersection.x_range,
                intersection.y_range,
                range(self.z_range.start, intersection.z_range.start)
            ))

        if intersection.z_range.stop < self.z_range.stop:
            result.append(Cube(
                intersection.x_range,
                intersection.y_range,
                range(intersection.z_range.stop, self.z_range.stop)
            ))

        return [c for c in result if not c.is_empty()]

    def slice_x(self, x: int) -> List['Cube']:
        """Slice the cube at an x coordinate"""
        if x <= self.x_range.start or x >= self.x_range.stop:
            return [self]

        return [
            Cube(range(self.x_range.start, x), self.y_range, self.z_range),
            Cube(range(x, self.x_range.stop), self.y_range, self.z_range)
        ]

    def slice_y(self, y: int) -> List['Cube']:
        """Slice the cube at a y coordinate"""
        if y <= self.y_range.start or y >= self.y_range.stop:
            return [self]

        return [
            Cube(self.x_range, range(self.y_range.start, y), self.z_range),
            Cube(self.x_range, range(y, self.y_range.stop), self.z_range)
        ]

    def get_points(self) -> Set[Point]:
        """Get all points in the cube"""
        points = set()
        for x in self.x_range:
            for y in self.y_range:
                for z in self.z_range:
                    points.add(Point(x, y, z))
        return points

    def size(self) -> int:
        """Get the volume of the cube"""
        return len(self.x_range) * len(self.y_range) * len(self.z_range)

    def is_empty(self) -> bool:
        """Check if the cube is empty"""
        return (len(self.x_range) == 0 or
                len(self.y_range) == 0 or
                len(self.z_range) == 0)

    def is_not_empty(self) -> bool:
        """Check if the cube is not empty"""
        return not self.is_empty()

    @staticmethod
    def _ranges_overlap(r1: range, r2: range) -> bool:
        """Check if two ranges overlap"""
        return r1.start < r2.stop and r2.start < r1.stop
