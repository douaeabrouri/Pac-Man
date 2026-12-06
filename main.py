from src.direction import Direction, TileMaze
from src.position import Position
from draw import generate_maze, build_tiles, draw_maze, MAZE_H, MAZE_W
from src.ghosts import Blinky
import sys
from constants import WIDTH, HEIGHT
from  src.player import Player
import pygame
from pathlib import Path

BASE = Path(__file__).parent
FRAMES_DIR = BASE / "src" / "assets" / "characters"

GAMES_FRAMES = {
    "pacman": [
        "pacman/1.png",  "pacman/3.png",
        "pacman/5.png", "pacman/6.png",
    ],
    "red_ghost": [
        "red_ghost/down1.png", "red_ghost/down2.png",
        "red_ghost/left1.png", "red_ghost/left2.png",
        "red_ghost/right1.png", "red_ghost/right2.png",
        "red_ghost/up1.png", "red_ghost/up2.png",
    ],
}

keys = {
    pygame.K_UP: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
}

ANGLE = {Direction.RIGHT: 0, Direction.UP: 90 , Direction.DOWN: 270}
ANIM_MS = 100
GHOST_MS = 200

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pac-Man")
    clock = pygame.time.Clock()
    maze = generate_maze(MAZE_W, MAZE_H, seed=42)
    tiles = build_tiles(maze)
    tile_maze = TileMaze(tiles)
    th, tw = len(tiles), len(tiles[0])
    size = min(WIDTH // tw, HEIGHT // th)
    ox = (WIDTH - size * tw) // 2
    oy = (HEIGHT - size * th) // 2

    player_images = [
        pygame.transform.scale(
            pygame.image.load(FRAMES_DIR/path).convert_alpha(), (size, size))
        for path in GAMES_FRAMES["pacman"]
    ]
    blinky_images = [
        pygame.transform.scale(
            pygame.image.load(FRAMES_DIR/path).convert_alpha(), (size, size))
        for path in GAMES_FRAMES["red_ghost"]
    ]

    player = Player(Position(11, 9))
    blinky = Blinky(Position(1, 1), corner=Position(1, 1))

    player_timer = 0
    ghost_timer = 0
    current_frame = 0
    ghost_frame = 0
    running = True
    while running:
        
        dt = clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    break
                key = keys.get(event.key, None)
                if key == None :
                    continue 
                player.set_direction(key)
                player.step(tile_maze)

        player_timer += dt
        if player_timer >= ANIM_MS:
            player_timer -= ANIM_MS
            current_frame = (current_frame + 1) % len(player_images)
        image = player_images[current_frame]
        
        ghost_timer += dt
        if ghost_timer >= GHOST_MS:
            ghost_timer -= GHOST_MS
            blinky.step(tile_maze, player)
            ghost_frame = (ghost_frame + 1) % len(blinky_images)
        blinky_image = blinky_images[ghost_frame]

                    
        if player.direction == Direction.LEFT:
            image = pygame.transform.flip(image, True, False)
        elif player.direction is not None:
            image = pygame.transform.rotate(
                image,
                ANGLE[player.direction]
            )
        draw_maze(screen, maze)
        px = ox + player.position.column * size
        py = oy + player.position.row * size
        gx = ox + blinky.position.column * size
        gy = oy + blinky.position.row * size
        screen.blit(image, (px, py))
        screen.blit(blinky_image, (gx, gy))
        pygame.display.flip()
    pygame.quit()
    sys.exit(0)

main()