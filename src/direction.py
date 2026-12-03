from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from position import Position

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


class TileMaze:

    def __init__(self, tiles: list[list[bool]]) -> None:
        self.tiles = tiles
        self.rows = len(tiles)
        self.columns = len(tiles[0]) if self.rows > 0 else 0

    def is_bounds(self, position: "Position") -> bool:
        return 0 <= position.row < self.rows and 0 <= position.column < self.columns

    def is_wall(self, position: "Position") -> bool:
        if not self.is_bounds(position):
            return True
        return self.tiles[position.row][position.column]

    def can_i_move(self, position: "Position", direction: "Direction") -> bool:
        next_position = position.move(direction)
        if not self.is_bounds(next_position):
            return False
        return  not self.is_wall(next_position)