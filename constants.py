from src.direction import Direction

ROW = 1590
COLOMN = 2050
BLACK = (0, 0, 0)
PINK = (20, 52, 164)
PELLET = (250, 185, 176)
WIDTH = ROW
HEIGHT = COLOMN
TILE = 75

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
    "eaten_red": {
        Direction.DOWN:  ["eaten_red/down1.png",  "eaten_red/down2.png", "eaten_red/down3.png",  "eaten_red/down4.png", "eaten_red/down5.png",  "eaten_red/down6.png"],
        Direction.LEFT:  ["eaten_red/left1.png",  "eaten_red/left2.png", "eaten_red/left3.png",  "eaten_red/left4.png", "eaten_red/left5.png",  "eaten_red/left6.png"],
        Direction.RIGHT: ["eaten_red/right1.png",  "eaten_red/right2.png", "eaten_red/right3.png",  "eaten_red/right4.png", "eaten_red/right5.png",  "eaten_red/right6.png"],
        Direction.UP:    ["eaten_red/up1.png",  "eaten_red/up2.png", "eaten_red/up3.png",  "eaten_red/up4.png", "eaten_red/up5.png",  "eaten_red/up6.png"],
    },
}
