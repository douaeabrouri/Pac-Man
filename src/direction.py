from enum import Enum

class Direction(Enum):
    RIGHT = (0, 1)
    LEFT = (0, -1)
    UP = (-1, 0)
    DOWN = (1, 0)

    def opposite(self):
        if self == Direction.RIGHT:
            return Direction.LEFT
        elif self == Direction.LEFT:
            return Direction.RIGHT
        elif self == Direction.UP:
            return Direction.DOWN
        elif self == Direction.DOWN:
            return Direction.UP