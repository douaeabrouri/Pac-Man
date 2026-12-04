from src.direction import Direction, TileMaze
from src.position import Position
from draw import generate_maze, build_tiles, draw_maze
import sys
import pygame

ROW = 1590
COLOMN = 2050
WIDTH = ROW
HEIGHT = COLOMN

gamesIcons = {
    "pacman": [
        "assets/pacman/1.png", "assets/pacman/2.png", "assets/pacman/3.png",
        "assets/pacman/4.png","assets/pacman/5.png", "assets/pacman/6.png",
        "assets/pacman/7.png", "assets/pacman/8.png",
    ],
}

keys = {
    pygame.K_UP: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
}

ANGLE = {Direction.RIGHT: 0, Direction.UP: 90, Direction.LEFT: 180, Direction.DOWN: 270}

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pac-Man")
    maze = generate_maze(WIDTH, HEIGHT, seed=42)
    clock = pygame.time.Clock()
    tiles = build_tiles(maze)
    tile_maze = TileMaze(tiles)
    th, tw = len(tiles), len(tiles[0])
    size = min(WIDTH // tw, HEIGHT // th)
    ox = (WIDTH - size * tw) // 2
    oy = (HEIGHT - size * th) // 2
    player = Player(Position(1, 1))
    step_timer = 0
    step_ms = 150

    running = True
    while running:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    sys.exit()
                elif event.key in keys:
                    player.next_direction = keys[event.key]

        draw_maze(screen, maze)
        pygame.display.flip()
        clock.quit(30)
        step_timer += dt
        if step_timer >= STEP_MS:
            step_timer -= STEP_MS
            player.step(tile_maze)
        
        px = ox + player.position.column * size + size // 2
        py = oy + player.position.row * size + size // 2
        current_frame = 0
        for i, icon in enumerate(gamesIcons["pacman"]):
            screen.blit(icon[current_frame], (px - size //2, py - size // 2))
            current_frame = (current_frame + 1) % len(gamesIcons[pacman])
    pygame.quit()

main()