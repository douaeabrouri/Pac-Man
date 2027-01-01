import random
import sys
from dataclasses import dataclass
import pygame
from constants import (
    BLACK, PINK, PELLET,
    WIDTH, HEIGHT, TILE, DIRS, WALL_DIRS,
    OPPOSITE, GLYPH_4, GLYPH_2
)
from mazegenerator import MazeGenerator
from src.tilemaze import TileMaze
from src.position import Position
import random
from helper_function import draw_circle_pixels, draw_rect_pixels

def _odd_tiles(pixels: int) -> int:
    """Largest odd number of tiles that fits in `pixels`."""
    n = pixels // TILE
    return n if n % 2 == 1 else n - 1

MAZE_W = (_odd_tiles(WIDTH) - 1) // 2
MAZE_H = (_odd_tiles(HEIGHT) - 1) // 2



# @dataclass
# class Maze:
#     """Walls between cells: walls[y][x][dir] is True if that side is closed."""

#     width: int
#     height: int
#     walls: list[list[dict[str, bool]]]
#     blocked: set[tuple[int, int]]


# def pattern_42(width: int, height: int) -> set[tuple[int, int]]:
#     """Return the cells forming '42' centered in the maze."""
#     pw, ph = 7, 5
#     if width < pw + 2 or height < ph + 2:
#         return set()
#     ox, oy = (width - pw) // 2, (height - ph) // 2
#     cells: set[tuple[int, int]] = set()
#     for glyph, gx in ((GLYPH_4, 0), (GLYPH_2, 4)):
#         for ry, row in enumerate(glyph):
#             for rx, ch in enumerate(row):
#                 if ch == "X":
#                     cells.add((ox + gx + rx, oy + ry))
#     return cells

def game_over(screen, width, height, game_over: bool) -> None:
    if game_over:
        font = pygame.font.SysFont("Arial", 60, bold=40)
        text = font.render("GAME OVER", True, (255,0,0))
        text_rect = text.get_rect(center=(width // 2, height // 2))
        screen.blit(text, text_rect)


# def generate_maze(width: int, height: int, seed: int | None) -> Maze:
#     """PLACEHOLDER generator: replace the body with the assigned
#     A-Maze-ing package and convert its output to Maze."""
#     rng = random.Random(seed)
#     blocked = pattern_42(width, height)
#     walls = [[{d: True for d in DIRS} for _ in range(width)]
#              for _ in range(height)]

#     def inside(x: int, y: int) -> bool:
#         return 0 <= x < width and 0 <= y < height and (x, y) not in blocked

#     seen = {(0, 0)}
#     stack = [(0, 0)]
#     while stack:
#         x, y = stack[-1]
#         options = [(d, x + dx, y + dy) for d, (dx, dy) in DIRS.items()
#                    if inside(x + dx, y + dy) and (x + dx, y + dy) not in seen]
#         if not options:
#             stack.pop()
#             continue
#         d, nx, ny = rng.choice(options)
#         walls[y][x][d] = False
#         walls[ny][nx][OPPOSITE[d]] = False
#         seen.add((nx, ny))
#         stack.append((nx, ny))

#     for _ in range(width * height // 4):  # loops: PERFECT = False
#         x, y = rng.randrange(width), rng.randrange(height)
#         d = rng.choice(list(DIRS))
#         dx, dy = DIRS[d]
#         if inside(x, y) and inside(x + dx, y + dy):
#             walls[y][x][d] = False
#             walls[y + dy][x + dx][OPPOSITE[d]] = False
#     return Maze(width, height, walls, blocked)


# def build_tiles(maze: Maze) -> list[list[bool]]:
#     """Convert the maze to a tile grid. True = wall tile, False = corridor."""
#     tw, th = 2 * maze.width + 1, 2 * maze.height + 1
#     tiles = [[True] * tw for _ in range(th)]
#     for y in range(maze.height):
#         for x in range(maze.width):
#             if (x, y) in maze.blocked:
#                 continue
#             tiles[2 * y + 1][2 * x + 1] = False
#             for d, (dx, dy) in DIRS.items():
#                 if not maze.walls[y][x][d]:
#                     tiles[2 * y + 1 + dy][2 * x + 1 + dx] = False
#     return tiles

def get_level_seed(config: dict, level_pos: int) -> int:
    if level_pos == 1:
        return config["seed"]
    return random.randint(1, 1_000_000)

print(get_level_seed({"seed": 42}, 2))
print(get_level_seed({"seed": 42}, 3))
print(get_level_seed({"seed": 42}, 4))

def generate_maze(width: int, height: int, seed: int) -> list[list[int]]:
    maze = MazeGenerator(size=(width, height), seed=seed, perfect=False)
    return maze.maze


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


def draw_walls(screen: pygame.Surface, tiles: list[list[bool]],
               size: int, ox: int, oy: int) -> None:
    """Draw wall tiles as PINK outlined shapes (PINK pass, then black pass)."""
    th, tw = len(tiles), len(tiles[0])
    t = max(2, size // 10)          # outline thickness
    r = size // 3                   # corner radius

    def wall(x: int, y: int) -> bool:
        return 0 <= x < tw and 0 <= y < th and tiles[y][x]

    for inset, color in ((0, PINK), (t, BLACK)):
        rad = max(0, r - inset)
        for y in range(th):
            for x in range(tw):
                if not tiles[y][x]:
                    continue
                px, py = ox + x * size, oy + y * size
                # pygame.draw.rect(
                #     screen, color,
                #     (px + inset, py + inset, size - 2 * inset,
                #      size - 2 * inset), border_radius=rad)
                draw_rect_pixels(screen, color, px + inset, py + inset, 
                                    size - 2 * inset, size - 2 * inset)
                if wall(x + 1, y):
                    # pygame.draw.rect(
                    #     screen, color,
                    #     (px + size // 2, py + inset, size, size - 2 * inset))
                    draw_rect_pixels(screen, color, px + size // 2, py + inset, size, size - 2 * inset)
                if wall(x, y + 1):      # bridge to the bottom neighbour
                    # pygame.draw.rect(
                    #     screen, color,
                    #     (px + inset, py + size // 2, size - 2 * inset, size))
                    draw_rect_pixels(screen, color, px + inset, py + size // 2, size - 2 * inset, size)
                if inset and wall(x + 1, y) and wall(x, y + 1) \
                        and wall(x + 1, y + 1):
                    # pygame.draw.rect(
                    #     screen, color,
                    #     (px + size - inset, py + size - inset,
                    #      2 * inset, 2 * inset))
                    draw_rect_pixels(screen, color, px + size - inset, py + size - inset, 2 * inset, 2 * inset)


def draw_pellets(screen: pygame.Surface, pacgums: set, super_pacgums: set,
                 size: int, ox: int, oy: int) -> None:
    """Draw the remaining pacgums and super-pacgums at their tile positions."""
    for position in super_pacgums:
        x = position.column
        y = position.row
        cx = ox + x * size + size // 2
        cy = oy + y * size + size // 2

        draw_circle_pixels(screen, PELLET, cx, cy, size // 3)

    for position in pacgums:
        x = position.column
        y = position.row
        cx = ox + x * size + size // 2
        cy = oy + y * size + size // 2
        s = max(3, size // 6)

        draw_rect_pixels(screen, PELLET, cx - s // 2, cy - s // 2, s, s)


# def draw_maze(screen: pygame.Surface, tiles: list[list[bool]]) -> None:
#     """Draw the whole maze centered in the window."""
#     # tiles = build_tiles(maze)
#     th, tw = len(tiles), len(tiles[0])
#     # size = min(WIDTH // tw, HEIGHT // th)
#     # ox = (WIDTH - size * tw) // 2
#     # oy = (HEIGHT - size * th) // 2
#     width, height = screen.get_size()

#     size = min(width // tw, height // th)
#     ox = (width - size * tw) // 2
#     oy = (height - size * th) // 2
#     #
#     screen.fill(BLACK)
#     draw_walls(screen, tiles, size, ox, oy)
#     # draw_42(screen, maze, size, ox, oy)
#     draw_pellets(screen, tiles, size, ox, oy)


def get_player_spawn(tilemaze: TileMaze) -> Position:
    cy = tilemaze.rows // 2
    cx = tilemaze.columns // 2
    center_pos = Position(cy, cx)
    if not tilemaze.is_wall(center_pos):
        return center_pos
    max_distance = cy + cx
    for d in range(1, max_distance + 1):
        for dy in range(-d, d + 1):
            dx1 = d - abs(dy)
            dx2 = -dx1
            center_pos = Position(cy + dy, cx + dx1)
            if not tilemaze.is_wall(center_pos):
                return center_pos
            center_pos = Position(cy + dy, cx + dx2)
            if not tilemaze.is_wall(center_pos):
                return center_pos   