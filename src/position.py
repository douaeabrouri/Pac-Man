from .direction import Direction
from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    row: int
    column: int

    @property
    def coordinates(self):
        return self.row, self.column


    def move(self, direction: Direction):
        if hasattr(direction, "value") == False:
            return
        row_change, column_change = direction.value

        return Position(
            self.row + row_change,
            self.column + column_change
        )

    def distance_to(self, other: "Position") -> int:
        row_difference = abs(self.row - other.row)
        column_difference = abs(self.column - other.column)
        return row_difference + column_difference
