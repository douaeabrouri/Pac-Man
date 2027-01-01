from dataclasses import dataclass
from .position import Position
from .direction import Direction
from .tilemaze import TileMaze


class Player:

    def __init__(self, position: Position, score: int, lives: int):
        self.position = position
        self.start_position = position
        self.direction = None
        self.next_direction = None
        self.score = score
        self.lives = lives
        self.game_over: bool = False
        
    def reset(self) -> None:
        self.position = self.start_position
        self.direction = None
        self.next_direction = None

    def is_dead(self) -> bool:
        return (self.lives <= 0)

    # def add_score(self, things: str) -> None:
    #     if things == "pacgum" or things == "ghost":
    #        self.score += 200
    #     elif things == "fruit":
    #         self.score += 100
    #     else:
    #         return
    def add_score(self, points: int) -> None:
            self.score += points
 
    def step(self, maze: TileMaze) -> None:
        if self.next_direction is not None and maze.can_i_move(self.position, self.next_direction):
            self.direction = self.next_direction
            self.next_direction = None
        if self.direction is not None and maze.can_i_move(self.position, self.direction):
            self.position =  self.position.move(self.direction)

    def set_direction(self, direction: Direction):
        self.next_direction = direction