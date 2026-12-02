from enum import Enum
from dataclasses import dataclass


class Direction(Enum):
    RIGHT = (+1,0)
    LEFT = (-1,0)
    UP = (0,-1)
    DOWN = (0,+1)
    
    def the_row_value(self):
        return self.value[1]
    
    def the_column_value(self):
        return self.value[0]

    def opposite(self):
        if self == Direction.RIGHT:
            return Direction.LEFT
        elif self == Direction.LEFT:
            return Direction.RIGHT
        elif self == Direction.UP:
            return Direction.DOWN
        elif self == Direction.DOWN:
            return Direction.UP

@dataclass
class TileMaze:
    