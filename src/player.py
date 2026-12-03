from dataclasses import dataclass
from position import Position
from direction import Direction


@dataclass
class Player:

    def __init__(self, position: "Position", direction: "Direction", next_direction: "Direction")
        position: "Position"
        direction: "Direction"
        next_direction: "Direction"


    def step(maze: "TileMaze"):

        if self.next_direction is not None and maze.can_i_move(self.position, self.next_direction):
            self.direction = self.next_direction
            self.next_direction = None
        if self.direction is not None and maze.can_i_move(self.position, self.direction):
            self.position =  self.position.move(self.direction) 

