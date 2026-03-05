"""
Direction enum for snake movement.
"""
from enum import Enum


class Direction(Enum):
    """Represents the four possible directions the snake can move."""
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

    @classmethod
    def from_key(cls, key: str) -> 'Direction':
        """Convert arrow key to Direction."""
        mapping = {
            'UP': cls.UP,
            'DOWN': cls.DOWN,
            'LEFT': cls.LEFT,
            'RIGHT': cls.RIGHT,
            'w': cls.UP,
            's': cls.DOWN,
            'a': cls.LEFT,
            'd': cls.RIGHT,
        }
        return mapping.get(key, cls.RIGHT)

    def opposite(self) -> 'Direction':
        """Return the opposite direction."""
        mapping = {
            self.UP: Direction.DOWN,
            self.DOWN: Direction.UP,
            self.LEFT: Direction.RIGHT,
            self.RIGHT: Direction.LEFT,
        }
        return mapping[self]