ROW = 1590
COLOMN = 2050
BLACK = (0, 0, 0)
PINK = (255, 182, 193)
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