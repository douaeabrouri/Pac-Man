from dataclasses import dataclass
from .position import Position
from .direction import Direction, TileMaze


class Player:

    def __init__(self, position: Position):
        self.position = position
        self.direction = None
        self.next_direction = None


    def step(self, maze: TileMaze) -> None:
        if self.next_direction is not None and maze.can_i_move(self.position, self.next_direction):
            self.direction = self.next_direction
            self.next_direction = None
        if self.direction is not None and maze.can_i_move(self.position, self.direction):
            self.position =  self.position.move(self.direction) 

    def set_direction(self, direction: Direction):
        self.next_direction = direction
        print(f"next_direction: {self.next_direction}")