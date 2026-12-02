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
        column_difference = abs(self.column - other.column)
        return row_difference + column_difference


if __name__ == "__main__":

    pos1 = Position(0,0)
    pos2 = Position(2,3)
    print(pos1.distance_to(pos2))
    print(pos1.move(Direction.UP))
    print(pos1)
    print(Position(3, 4).distance_to(Position(0, 0))) 
