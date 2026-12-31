from constants import WALL_DIRS
from mazegenerator import MazeGenerator
from src.tilemaze import TileMaze
from src.position import Position
from src.ghosts import bfs

def has_wall(cell: int, wall: int) -> bool:
    return cell & wall != 0

def build_tiles(maze: list[list[int]]) -> list[list[bool]]:
    """Convert the maze to a tile grid. True = wall tile, False = corridor."""
    height = len(maze) #1
    width = len(maze[0]) #2
    tw, th = 2 * width + 1, 2 * height + 1
    tiles = [[True] * tw for _ in range(th)]
    for y in range(height):
        for x in range(width):
            if maze[y][x] == 15:
                continue
            tiles[2 * y + 1][2 * x + 1] = False
            for wall, (dx, dy) in WALL_DIRS.items():
                if not has_wall(maze[y][x], wall):
                    tiles[2 * y + 1 + dy][2 * x + 1 + dx] = False
    return tiles

# def get_player_spawn(tilemaze: TileMaze) -> Position:
#     cy = tilemaze.rows // 2
#     cx = tilemaze.columns // 2
#     center_pos = Position(cy, cx)
#     if not tilemaze.is_wall(center_pos):
#         return center_pos
#     for d in range(1, min(tilemaze.rows, tilemaze.columns)):
#         for dy in range(-d, d + 1):
#             dx1 = d - abs(dy)
#             dx2 = -x1
#             center_pos = Position(cy + dy, cx + dx1)
#             if not tilemaze.is_wall(center_pos):
#                 return center_pos
#             center_pos = Position(cy + dy, cx + dx2)
#             if not tilemaze.is_wall(center_pos):
#                 return center_pos           

if __name__ == "__main__":
    maze = MazeGenerator(size = (15, 15), seed=42, perfect=False)

    # print(maze.maze)
    tiles = build_tiles(maze.maze)

    tilemaze = TileMaze(tiles)
    print(get_player_spawn(tilemaze))
    # start = Position(1, 1)
    # if not tilemaze.is_wall(start):
    #     for y in range(tilemaze.rows):
    #         for x in range(tilemaze.columns):
    #             if tilemaze.is_wall(Position(y, x)) is None:
    #                 if not bfs(tilemaze, start, Position(y, x)):
    #                     print(y,x)

    # def generate_maze(width: int, height: int, seed: int) -> list[list[int]]:
    #     maze = MazeGenerator(size=(width, height), seed=seed, perfect=False)
    #     return maze.maze
        
        
    # maze = generate_maze(15, 17, 42)
    # print(len(maze))
    # print(len(maze[0]))
    # draw(tiles)