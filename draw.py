# from constants import ROW, COLOMN
# import pygame

# pygame.init()
# screen = pygame.display.set_mode((ROW, COLOMN))
# pygame.display.set_caption("Pac-Man")
# clock = pygame.time.Clock()
# running = True

# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     pygame.display.flip()
#     clock.tick(60)

# pygame.quit()
"""Classic Pac-Man look: blue outlined walls, pink pacgums, 42 in the middle.

The maze is stored as walls BETWEEN cells (A-Maze-ing style) and converted to
a tile grid (2w+1 x 2h+1) so walls can be drawn as thick outlined shapes.
"""

import random
import sys
from dataclasses import dataclass

import pygame

ROW = 1590      # window width  (length of a row)
COLOMN = 2050   # window height (length of a column)

WIDTH = ROW
HEIGHT = COLOMN

TILE = 55  # wanted tile size in pixels (smaller = bigger maze)


def _odd_tiles(pixels: int) -> int:
    """Largest odd number of tiles that fits in `pixels`."""
    n = pixels // TILE
    return n if n % 2 == 1 else n - 1


# Maze size in CELLS, derived so the maze fills the whole window
MAZE_W = (_odd_tiles(WIDTH) - 1) // 2
MAZE_H = (_odd_tiles(HEIGHT) - 1) // 2

BLACK = (0, 0, 0)
BLUE = (33, 33, 255)
PELLET = (250, 185, 176)

DIRS: dict[str, tuple[int, int]] = {
    "N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)
}
OPPOSITE = {"N": "S", "S": "N", "E": "W", "W": "E"}

GLYPH_4 = ["X.X",
           "X.X",
           "XXX",
           "..X",
           "..X"]
GLYPH_2 = ["XXX",
           "..X",
           "XXX",
           "X..",
           "XXX"]


@dataclass
class Maze:
    """Walls between cells: walls[y][x][dir] is True if that side is closed."""

    width: int
    height: int
    walls: list[list[dict[str, bool]]]
    blocked: set[tuple[int, int]]


def pattern_42(width: int, height: int) -> set[tuple[int, int]]:
    """Return the cells forming '42' centered in the maze."""
    pw, ph = 7, 5
    if width < pw + 2 or height < ph + 2:
        return set()
    ox, oy = (width - pw) // 2, (height - ph) // 2
    cells: set[tuple[int, int]] = set()
    for glyph, gx in ((GLYPH_4, 0), (GLYPH_2, 4)):
        for ry, row in enumerate(glyph):
            for rx, ch in enumerate(row):
                if ch == "X":
                    cells.add((ox + gx + rx, oy + ry))
    return cells


def generate_maze(width: int, height: int, seed: int | None) -> Maze:
    """PLACEHOLDER generator: replace the body with the assigned
    A-Maze-ing package and convert its output to Maze."""
    rng = random.Random(seed)
    blocked = pattern_42(width, height)
    walls = [[{d: True for d in DIRS} for _ in range(width)]
             for _ in range(height)]

    def inside(x: int, y: int) -> bool:
        return 0 <= x < width and 0 <= y < height and (x, y) not in blocked

    seen = {(0, 0)}
    stack = [(0, 0)]
    while stack:
        x, y = stack[-1]
        options = [(d, x + dx, y + dy) for d, (dx, dy) in DIRS.items()
                   if inside(x + dx, y + dy) and (x + dx, y + dy) not in seen]
        if not options:
            stack.pop()
            continue
        d, nx, ny = rng.choice(options)
        walls[y][x][d] = False
        walls[ny][nx][OPPOSITE[d]] = False
        seen.add((nx, ny))
        stack.append((nx, ny))

    for _ in range(width * height // 4):  # loops: PERFECT = False
        x, y = rng.randrange(width), rng.randrange(height)
        d = rng.choice(list(DIRS))
        dx, dy = DIRS[d]
        if inside(x, y) and inside(x + dx, y + dy):
            walls[y][x][d] = False
            walls[y + dy][x + dx][OPPOSITE[d]] = False
    return Maze(width, height, walls, blocked)


def build_tiles(maze: Maze) -> list[list[bool]]:
    """Convert the maze to a tile grid. True = wall tile, False = corridor."""
    tw, th = 2 * maze.width + 1, 2 * maze.height + 1
    tiles = [[True] * tw for _ in range(th)]
    for y in range(maze.height):
        for x in range(maze.width):
            if (x, y) in maze.blocked:
                continue
            tiles[2 * y + 1][2 * x + 1] = False
            for d, (dx, dy) in DIRS.items():
                if not maze.walls[y][x][d]:
                    tiles[2 * y + 1 + dy][2 * x + 1 + dx] = False
    return tiles


def draw_walls(screen: pygame.Surface, tiles: list[list[bool]],
               size: int, ox: int, oy: int) -> None:
    """Draw wall tiles as blue outlined shapes (blue pass, then black pass)."""
    th, tw = len(tiles), len(tiles[0])
    t = max(2, size // 10)          # outline thickness
    r = size // 3                   # corner radius

    def wall(x: int, y: int) -> bool:
        return 0 <= x < tw and 0 <= y < th and tiles[y][x]

    for inset, color in ((0, BLUE), (t, BLACK)):
        rad = max(0, r - inset)
        for y in range(th):
            for x in range(tw):
                if not tiles[y][x]:
                    continue
                px, py = ox + x * size, oy + y * size
                pygame.draw.rect(
                    screen, color,
                    (px + inset, py + inset, size - 2 * inset,
                     size - 2 * inset), border_radius=rad)
                if wall(x + 1, y):      # bridge to the right neighbour
                    pygame.draw.rect(
                        screen, color,
                        (px + size // 2, py + inset, size, size - 2 * inset))
                if wall(x, y + 1):      # bridge to the bottom neighbour
                    pygame.draw.rect(
                        screen, color,
                        (px + inset, py + size // 2, size - 2 * inset, size))
                if inset and wall(x + 1, y) and wall(x, y + 1) \
                        and wall(x + 1, y + 1):
                    pygame.draw.rect(
                        screen, color,
                        (px + size - inset, py + size - inset,
                         2 * inset, 2 * inset))


def draw_pellets(screen: pygame.Surface, tiles: list[list[bool]],
                 size: int, ox: int, oy: int) -> None:
    """Pacgums on every corridor tile, super-pacgums in the 4 corners."""
    th, tw = len(tiles), len(tiles[0])
    corners = {(1, 1), (tw - 2, 1), (1, th - 2), (tw - 2, th - 2)}
    center = (tw // 2, th // 2)
    for y in range(th):
        for x in range(tw):
            if tiles[y][x]:
                continue
            cx = ox + x * size + size // 2
            cy = oy + y * size + size // 2
            if (x, y) in corners:
                pygame.draw.circle(screen, PELLET, (cx, cy), size // 3)
            elif (x, y) != center:
                s = max(3, size // 6)
                pygame.draw.rect(screen, PELLET,
                                 (cx - s // 2, cy - s // 2, s, s))


def draw_42(screen: pygame.Surface, maze: Maze,
            size: int, ox: int, oy: int) -> None:
    """Fill the '42' cells solid blue so the number is easy to read."""
    half = size // 2
    for x, y in maze.blocked:
        rect = pygame.Rect(ox + (2 * x + 1) * size - half,
                           oy + (2 * y + 1) * size - half,
                           2 * size, 2 * size)
        pygame.draw.rect(screen, BLUE, rect)


def draw_maze(screen: pygame.Surface, maze: Maze) -> None:
    """Draw the whole maze centered in the window."""
    tiles = build_tiles(maze)
    th, tw = len(tiles), len(tiles[0])
    size = min(WIDTH // tw, HEIGHT // th)
    ox = (WIDTH - size * tw) // 2
    oy = (HEIGHT - size * th) // 2
    screen.fill(BLACK)
    draw_walls(screen, tiles, size, ox, oy)
    draw_42(screen, maze, size, ox, oy)
    draw_pellets(screen, tiles, size, ox, oy)


def main() -> None:
    """Open the window and show the maze until closed."""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pac-Man")
    maze = generate_maze(MAZE_W, MAZE_H, seed=42)
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
        draw_maze(screen, maze)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
