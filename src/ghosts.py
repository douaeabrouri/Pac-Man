from .position import Position
from .direction import Direfction
from collections  import queue


class Ghosts:
    def  __init__(self. position, direction):
        self.positio = position
        self.direction = direction



class Blinky(Chosts):

    def next_step(nighbor, visited) -> bool:
        if neighbor in visited
           return False
        return True

    
    def BFS(self, goal: Position, start: Psition) -> list[Position]:
        neighbor: tuple(Position)   # it should be the next direction
        visited: set[Position]
        q: queue

        pacgirl_alive = True
        my_path = start
        while(!pacgirl_alive):
            if the_goal != my_path:
                if not next_step(neighbor, visited)
                    # I should change the neighbor
                else
                    q.append(my_path)
                    visited.append(my_path)
                    my_path = neighbor
            



