from .position import Position
from .direction import Direction


class TileMaze:

    def __init__(self, tiles: list[list[bool]]) -> None:
        self.tiles = tiles
        self.rows = len(tiles)
        self.columns = len(tiles[0])

    def is_bounds(self, position: "Position") -> bool:
        if hasattr(position, "row") == False:
            return
        return (
            0 <= position.row < self.rows
            and 0 <= position.column < self.columns
        )

    def is_wall(self, position: "Position") -> bool:
        if not self.is_bounds(position):
            return True
        return self.tiles[position.row][position.column]
    

    def can_i_move(
        self,
        position: "Position",
        direction: Direction
    ) -> bool:
        next_position = position.move(direction)
        if not self.is_bounds(next_position):
            return False
        return not self.is_wall(next_position)


    def corners(self) -> list[Position]:
        last_row = self.rows - 2
        last_col = self.columns - 2
        return [
            Position(1, 1),
            Position(1, last_col),
            Position(last_row, 1),
            Position(last_row, last_col),
        ]
