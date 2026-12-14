from src.position import Position
from math import hypot
import pygame


def blur_surface(surface: pygame, factor: int = 8) -> pygame.Surface:
    w, h = surface.get_size()
    small = pygame.transform.smoothscale(surface, (w // factor, h // factor))
    return pygame.transform.smoothscale(small, (w, h))


def too_close(a: tuple[float, float], b: tuple[float, float], limit: float = 0.5) -> bool:
    return hypot(a[0] - b[0], a[1] - b[1]) <= limit


def lerp_cell(prev: Position, now: Position, progress: float) -> tuple[float, float]:
    row = prev.row + (now.row - prev.row) * progress
    col = prev.column + (now.column - prev.column) * progress
    return row, col

def lerp_pixel(prev: Position, now: Position, progress: float,
               ox: int, oy: int, size: int) -> tuple[int, int]:
    col = prev.column + (now.column - prev.column) * progress
    row = prev.row + (now.row - prev.row) * progress
    return int(ox + col * size), int(oy + row * size)
