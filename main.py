from src.direction import Direction, TileMaze
from src.position import Position
from draw import generate_maze, build_tiles, draw_maze, MAZE_H, MAZE_W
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
    "RED_GHOST": [
        
    ]

}

keys = {
    pygame.K_UP: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
}

ANGLE = {Direction.RIGHT: 0, Direction.UP: 90 , Direction.DOWN: 270}
ANIM_MS = 100

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pac-Man")
    clock = pygame.time.Clock()
    maze = generate_maze(MAZE_W, MAZE_H, seed=42)
    tiles = build_tiles(maze)
    tile_maze = TileMaze(tiles)
    print(f"Tile maze = {tile_maze.tiles}")
    th, tw = len(tiles), len(tiles[0])
    size = min(WIDTH // tw, HEIGHT // th)
    ox = (WIDTH - size * tw) // 2
    oy = (HEIGHT - size * th) // 2

    player_images = [
        pygame.transform.scale(
            pygame.image.load(FRAMES_DIR/path).convert_alpha(), (size, size))
        for path in GAMES_FRAMES["pacman"]
    ]
    player = Player(Position(11, 9))

    animation_timer = 0
    step_timer = 0
    current_frame = 0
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

        animation_timer += dt
        if animation_timer >= ANIM_MS:
            animation_timer -= ANIM_MS
            current_frame = (current_frame + 1) % len(player_images)
                    
        image = player_images[current_frame]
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
        screen.blit(image, (px, py))
        pygame.display.flip()
    pygame.quit()
    sys.exit(0)


main()