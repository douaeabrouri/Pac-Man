from .direction import Direction
from dataclasses import dataclass


@dataclass
class Position:

    row: int
    column: int

    def move(self, Direction:"Direction"):
        self.row += Direction.the_row_value()
        self.column += Direction.the_column_value()
        return self

    def distance_to(self, other: "Position") -> int:
        row_difference = abs(self.row - other.row)
        column_difference = abs(self.column - other.column)
        return row_difference + column_difference
