from src.direction import Direction
from src.position import Position
from pathlib import Path
import pygame

ROW = 1590
COLOMN = 2050
BLACK = (0, 0, 0)
PINK = (20, 52, 164)
PELLET = (255, 244, 79)
WIDTH = ROW
HEIGHT = COLOMN
TILE = 75
BASE = Path(__file__).parent
FRAMES_DIR = BASE / "src" / "assets" / "characters"
ANGLE = {Direction.RIGHT: 0, Direction.UP: 90 , Direction.DOWN: 270}
ANIM_MS = 100
GHOST_MS = 350
DIRS: dict[str, tuple[int, int]] = {
    "N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)
}

WALL_DIRS: dict[str, tuple[int, int]] = {
    1: (0, -1), 2: (1, 0), 4: (0, 1), 8: (-1, 0)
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

# score_position = [
#     Position(1, 1),
#     Position(1, 19),
#     Position(25, 1),
#     Position(25, 19),
# ]
keys = {
    pygame.K_UP: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
}

GAMES_FRAMES = {
    "pacman": [
        "pacman/1.png",  "pacman/3.png",
        "pacman/5.png", "pacman/6.png",
    ],
    "pacman_destroy": [
        "pacman-destroy/1.png", "pacman-destroy/2.png",
        "pacman-destroy/3.png", "pacman-destroy/4.png",
        "pacman-destroy/5.png", "pacman-destroy/6.png",
    ],
    "red_ghost": {
        Direction.DOWN:  ["red_ghost/down1.png",  "red_ghost/down2.png"],
        Direction.LEFT:  ["red_ghost/left1.png",  "red_ghost/left2.png"],
        Direction.RIGHT: ["red_ghost/right1.png", "red_ghost/right2.png"],
        Direction.UP:    ["red_ghost/up1.png",    "red_ghost/up2.png"],
    },
    "pink_ghost": {
        Direction.DOWN:  ["pink_ghost/down1.png",  "pink_ghost/down2.png"],
        Direction.LEFT:  ["pink_ghost/left1.png",  "pink_ghost/left2.png"],
        Direction.RIGHT: ["pink_ghost/right1.png", "pink_ghost/right2.png"],
        Direction.UP:    ["pink_ghost/up1.png",    "pink_ghost/up2.png"],
    },
    "blue_ghost": {
        Direction.DOWN:  ["blue_ghost/down1.png",  "blue_ghost/down2.png"],
        Direction.LEFT:  ["blue_ghost/left1.png",  "blue_ghost/left2.png"],
        Direction.RIGHT: ["blue_ghost/right1.png", "blue_ghost/right2.png"],
        Direction.UP:    ["blue_ghost/up1.png",    "blue_ghost/up2.png"],  
    },
    "orange_ghost": {
        Direction.DOWN:  ["orange_ghost/down1.png",  "orange_ghost/down2.png"],
        Direction.LEFT:  ["orange_ghost/left1.png",  "orange_ghost/left2.png"],
        Direction.RIGHT: ["orange_ghost/right1.png", "orange_ghost/right2.png"],
        Direction.UP:    ["orange_ghost/up1.png",    "orange_ghost/up2.png"],          
    },
    "eaten_ghost": {
        Direction.DOWN:  ["eaten_ghost/down.png",  "eaten_ghost/down.png"],
        Direction.LEFT:  ["eaten_ghost/left.png",  "eaten_ghost/left.png"],
        Direction.RIGHT: ["eaten_ghost/right.png", "eaten_ghost/right.png"],
        Direction.UP:    ["eaten_ghost/up.png",    "eaten_ghost/up.png"],    
    },
}
