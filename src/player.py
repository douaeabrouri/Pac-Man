from dataclasses import dataclass
from position import Position
from direction import Direction


@dataclass
class Pacman:

    position: "Position"
    direction: "Direction"
    next_direction: "Direction"
    
    def can_i_move(self, direction: "Direction") -> bool:
        