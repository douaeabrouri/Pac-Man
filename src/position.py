from .direction import Direction
from dataclasses import dataclass


class Position:

    def __init__(self, row: int, column: int) -> None:
        self.row: int = row
        self.column: int = column

    def move(self, direction: Direction):
        row_change, column_change = direction.value

        return Position(
            self.row + row_change,
            self.column + column_change
        )

    def distance_to(self, other: "Position") -> int:
        row_difference = abs(self.row - other.row)
        column_difference = abs(self.column - other.column)
        return row_difference + column_difference
