import pygame
from constants import BLACK, PELLET
from draw import draw_pellets
from src.position import Position

surface = pygame.Surface((50, 50))

pacgums = {Position(2, 1), Position(2, 3)}
super_pacgums = {Position(1, 1), Position(1, 3)}

surface.fill(BLACK)
draw_pellets(surface, pacgums, super_pacgums, 10, 0, 0)

assert surface.get_at((15, 25))[:3] == PELLET
assert surface.get_at((15, 15))[:3] == PELLET

# Simulate consuming one pellet of each type
pacgums.remove(Position(2, 1))
super_pacgums.remove(Position(1, 1))

surface.fill(BLACK)
draw_pellets(surface, pacgums, super_pacgums, 10, 0, 0)

# Eaten pellets should disappear
assert surface.get_at((15, 25))[:3] == BLACK
assert surface.get_at((15, 15))[:3] == BLACK

# Remaining pellets should still be visible
assert surface.get_at((35, 25))[:3] == PELLET
assert surface.get_at((35, 15))[:3] == PELLET

print("All pellet rendering tests passed!")