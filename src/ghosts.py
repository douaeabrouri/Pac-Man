from .position import Position
from .direction import Direction, TileMaze
from .player import Player
from collections  import deque
from enum import Enum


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
    NORMAL = "normal"
    EDIBLE = "edible"
    EATEN = "eaten"

class Ghost:
    def __init__(self, start_position: Position, corner: Position):
        self.start_position = start_position
        self.position = start_position
        self.corner = corner
        self.direction = Direction.LEFT
        self.state = GhostState.NORMAL


class Blinky(Ghost):
    def __init__(self, start_position: Position, corner: Position) -> None:
        super().__init__(start_position, corner)

    def get_target(self, Maze,  player: Player):
    
        if self.state == GhostState.EATEN:
            return self.start_position
        if self.state == GhostState.EDIBLE:
            return self.get_flee_target(player, self.maze)
        return player.position

    def corners(self) -> list[Position]:
        last_row = self.rows - 2
        last_col = self.columns - 2
        return [Position(1, 1), Position(1, last_col),
                Position(last_row, 1), Position(last_row, last_col)]

    def get_flee_target(self, player, maze):
        
        best = None
        best_corner = -1
        for corner in maze.corners():
            d = corner.distance.to(player.position)
            if d > best_corner:
               best_corner = d
               best = corner
            else:
                continue
        return best

    def step(self, maze: TileMaze, player: Player) -> None:
        goal = self.get_target(maze, player)
        path = bfs(maze, self.position, goal)
        if not path:
            return
        next_cell = path[0]
        for d in Direction:
            if self.position.move(d) == next_cell:
                self.direction = d
                break
        self.position = next_cell

class Pinky(Ghost):
    def __init__(self, start_position: Position, corner: Position) -> None:
        super().__init__(start_position, corner)

    #TODO  i should use the bfs
    #TODO if player dosn´t move the atrget will be his position
    # other the position will be the 4 cell far way from the player

    def get_target(self, maze: TileMaze,  player: Player):
        direction = player.position
        if direction is None:
           return player.position
        for n in range(4, 0, -1):
            target = player.position
            for _ in range(n):
                # print(direction)
                target = target.move(direction)
                print(f"target: {target}")
                print("hey")
                if not maze.can_i_mov(self.position, target):
                    return target
        return player.position

    def step(self, maze: TileMaze, player: Player):
        goal = self.get_target(maze, player)
        path = bfs(maze, self.position, goal)
        if not path:
            return 
        next_cell = path[0]
        for d in Direction:
            if self.position.move(d) == next_cell:
                self.direction = d
                break
        self.position = next_cell
    