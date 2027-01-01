from src.position import Position
from math import hypot
import pygame
import time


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

class FrameClock:
    #replace perf_conuter by monotonic if the 2nd result is better
    def __init__(self):
        self.last_tick = time.perf_counter()

    def tick(self, fps):
        current_ts = time.perf_counter()
        processing_time = current_ts - self.last_tick

        desired_frame_duration = 1 / fps
        if processing_time < desired_frame_duration:
            waiting_time = desired_frame_duration - processing_time
            time.sleep(waiting_time)
        new_ts = time.perf_counter()
        elapsed_time = new_ts - self.last_tick
        self.last_tick = new_ts
        return  elapsed_time * 1000

    def reset(self):
        self.last_tick = time.perf_counter()

# clock = FrameClock()

# for _ in range(5):
#     time.sleep(0.05)
#     print(clock.tick(30))
# # print(time.get_clock_info("monotonic"))
# # print(time.get_clock_info("perf_counter"))

def draw_rect_pixels(surface, color, x, y, width, height):
    for i in range(x, x + width):
        for j in range(y, y + height):
            surface.set_at((i, j), color)


def draw_circle_pixels(surface, color, cx, cy, radius):
    for i in range(cx - radius, cx + radius + 1):
        for j in range(cy - radius, cy + radius + 1):
            if (i - cx) ** 2 + (j - cy) ** 2 <= radius ** 2:
                surface.set_at((i, j), color)

