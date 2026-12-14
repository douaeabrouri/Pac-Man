from .position import Position
from .direction import Direction
from .tilemaze import TileMaze
from .player import Player
from collections  import deque
from enum import Enum
import random 


def bfs(maze: TileMaze, start: Position, goal: Position):
    came_from: dict[Position, Position] = {}
    visited: set[Position] = {start}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        if current == goal:
            path = []
            cell = goal
            while(cell != start):
                path.append(cell)
                cell = came_from[cell]
            path.reverse()
            return path
        for direction in Direction:
            if not maze.can_i_move(current, direction):
                continue
            neighbour = current.move(direction)
            if neighbour in visited:
                continue
            visited.add(neighbour)
            came_from[neighbour] = current
            queue.append(neighbour)
    return None

class GhostState(Enum):
    NORMAL = ("normal", 350)
    EDIBLE = ("edible", 1000)
    EATEN = ("eaten", 180)
    def __init__(self, label: str, step_ms: int):
        self.label = label
        self.step_ms = step_ms

class Ghost:
    def __init__(self, start_position: Position, corner: Position):
        self.start_position = start_position
        self.position = start_position
        self.corner = corner
        self.direction = Direction.LEFT
        self.state = GhostState.NORMAL

    def step_ms(self) -> int:
        return self.state.step_ms
    
    def reset(self) -> None:
        self.position = self.start_position
        self.direction = Direction.LEFT
        self.state = GhostState.NORMAL

    def make_edible(self) -> None:
        if self.state == GhostState.EATEN:
            return
        self.state = GhostState.EDIBLE
        if self.direction is not None:
            self.direction = self.direction.opposite()
    
    def make_normal(self) -> None:
        if self.state == GhostState.EDIBLE:
            self.state = GhostState.NORMAL

    def get_eaten(self) -> None:
        if self.state == GhostState.EDIBLE:
            self.state = GhostState.EATEN

    def get_chase_target(self, maze: TileMaze, player: Player) -> Position:
        raise NotImplementedError

    def get_flee_target(self, maze: TileMaze, player: Player) -> Position:
        best = None
        best_distance = -1
        for corner in maze.corners():
            d = corner.distance_to(player.position)
            if d > best_distance:
                best_distance = d
                best = corner
        return best
    def random_step(self, maze: TileMaze) -> None:
        """Move one cell in a random open direction, avoiding a U-turn."""
        options = [d for d in Direction if maze.can_i_move(self.position, d)]
        if not options:
            return
        forward = [d for d in options
                if self.direction is None or d != self.direction.opposite()]
        chosen = random.choice(forward or options)   # forward is empty only at a dead end
        self.direction = chosen
        self.position = self.position.move(chosen)
    def get_target(self, maze: TileMaze, player: Player) -> Position:
        if self.state == GhostState.EATEN:
            return self.start_position
        if self.state == GhostState.EDIBLE:
            return self.get_flee_target(maze, player)
        return self.get_chase_target(maze, player)

    def step(self, maze: TileMaze, player: Player) -> None:
        if self.state == GhostState.EATEN and self.position == self.start_position:
            self.state = GhostState.NORMAL
            return 
        if self.state == GhostState.EDIBLE:
            self.random_step(maze)
            return
        goal = self.get_target(maze, player)
        try:
            path = bfs(maze, self.position, goal)
        except ValueError as e:
            print(f"ERROR: {e}")
        if not path:
            return
        next_cell = path[0]
        for d in Direction:
            if self.position.move(d) == next_cell:
                self.direction = d
                break
        self.position = next_cell


class Blinky(Ghost):
    def get_chase_target(self, maze, player):
        return player.position

class Pinky(Ghost):
    AHEAD = 4

    def get_chase_target(self, maze, player):
        if self.position.distance_to(player.position) <= self.AHEAD:
            return player.position
        if player.direction is None:
            return player.position
        for n in range(self.AHEAD, 0, -1):
            target = player.position
            for _ in range(n):
                target = target.move(player.direction)
            if not maze.is_wall(target):
                return target
        return player.position


class Clyde(Ghost):
    SHY_AHEAD = 8

    def get_chase_target(self, maze, player):
        if self.position.distance_to(player.position) > self.SHY_AHEAD:
            return player.position
        return self.corner

class Inky(Ghost):
    def __init__(self, start_position: Position, corner: Position, blinky: Ghost) -> None:
        super().__init__(start_position, corner)
        self.blinky = blinky

    DEPEND_AHEAD = 2
    def get_chase_target(self, maze, player):
        pivot = self.position
        if player.direction is not None:
            for _ in range(self.DEPEND_AHEAD):
                pivot = pivot.move(player.direction)
        b = self.blinky.position
        d_row = pivot.row - b.row
        d_column = pivot.column - b.column
        target = Position(pivot.row + d_row, pivot.column + d_column)
        if maze.is_wall(target):
            return player.position
        return target
