from direction import Direction
from dataclasses import dataclass


@dataclass
class Position:

    row: int
    column: int

    def move(self, Direction: Direction):
        self.row += Direction.the_row_value()
        self.column += Direction.the_column_value()

    def distance_to(self, other: "position") -> int:
        row_difference = abs(self.row - other.row)
        column_diffrence = abs(self.column - other.column)
        return row_difference + column_diffrence
