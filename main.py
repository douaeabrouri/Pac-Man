from src.direction import Direction, TileMaze
from src.position import Position
from draw import generate_maze, build_tiles, draw_maze, MAZE_H, MAZE_W
from src.ghosts import Blinky, Pinky, Inky, Clyde
import sys
from constants import WIDTH, HEIGHT, GAMES_FRAMES
from  src.player import Player
import pygame
from pathlib import Path

BASE = Path(__file__).parent
FRAMES_DIR = BASE / "src" / "assets" / "characters"

keys = {
    pygame.K_UP: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
}

ANGLE = {Direction.RIGHT: 0, Direction.UP: 90 , Direction.DOWN: 270}
ANIM_MS = 100
GHOST_MS = 350

def lerp_pixel(prev: Position, now: Position, progress: float,
               ox: int, oy: int, size: int) -> tuple[int, int]:
    col = prev.column + (now.column - prev.column) * progress
    row = prev.row + (now.row - prev.row) * progress
    return int(ox + col * size), int(oy + row * size)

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
    # player_destroy_images = [
    #     pygame.transform.scale(
    #         pygame.image.load(FRAMES_DIR/path).convert_alpha(), (size, size))
    #     for path in GAMES_FRAMES["pacman_destroy"]
    # ]
    blinky_images = {
        direction: [
            pygame.transform.scale(
                pygame.image.load(FRAMES_DIR / path).convert_alpha(), (size, size))
            for path in paths
        ]
        for direction, paths in GAMES_FRAMES["red_ghost"].items()
    }
    pinky_images = {
        direction: [
            pygame.transform.scale(
                pygame.image.load(FRAMES_DIR / path).convert_alpha(), (size, size))
            for path in paths
        ]
        for direction, paths in GAMES_FRAMES["pink_ghost"].items()
    }
    inky_images = {
        direction: [
            pygame.transform.scale(
                pygame.image.load(FRAMES_DIR / path).convert_alpha(), (size, size))
            for path in paths
        ]
        for direction, paths in GAMES_FRAMES["blue_ghost"].items()
    }
    clyde_images = {
        direction: [
            pygame.transform.scale(
                pygame.image.load(FRAMES_DIR / path).convert_alpha(), (size, size))
            for path in paths
        ]
        for direction, paths in GAMES_FRAMES["orange_ghost"].items()
    }


    player = Player(Position(11, 9))
    blinky = Blinky(Position(1, 1), corner=Position(1, 1))
    pinky = Pinky(Position(1, 17), corner=Position(1, 17))
    inky = Inky(Position(19, 1), corner=Position(19, 1))
    clyde = Clyde(Position(25, 19), corner=Position(25, 19))

    player_timer = 0
    ghost_timer = 0
    current_frame = 0
    red_ghost_frame = 0
    pink_ghost_frame = 0
    # player_dead_timer = 0
    red_ghost_prev = blinky.position
    pink_ghost_prev = pinky.position
    player_prev = player.position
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

        # if blinky.position.distance_to(player.position) <= 1:
        #     player_dead_timer += dt
        #     if player_dead_timer >= ANIM_MS:
        #         player_dead_timer -= ANIM_MS
        #         current_frame = (current_frame + 1) % len(player_destroy_images)
        #     image_dead = player_destroy_images[current_frame]
        #     screen.blit(image_dead, (ox, oy))
        #     break
        # else:
        player_timer += dt
        if player_timer >= ANIM_MS:
            player_timer -= ANIM_MS
            player_prev = player.position
            current_frame = (current_frame + 1) % len(player_images)
        image = player_images[current_frame]
        
        ghost_timer += dt
        if ghost_timer >= GHOST_MS:
            ghost_timer -= GHOST_MS
            red_ghost_prev = blinky.position
            pink_ghost_prev = pinky.position
            
                # break
            blinky.step(tile_maze, player)
            pinky.step(tile_maze, player)
            red_ghost_frame = (red_ghost_frame + 1) % len(blinky_images[blinky.direction])
            pink_ghost_frame = (pink_ghost_frame + 1) % len(pinky_images[pinky.direction])

        blinky_image = blinky_images[blinky.direction][red_ghost_frame]
        pinky_image = pinky_images[pinky.direction][pink_ghost_frame]
                    
        if player.direction == Direction.LEFT:
            image = pygame.transform.flip(image, True, False)
        elif player.direction is not None:
            image = pygame.transform.rotate(
                image,
                ANGLE[player.direction]
            )
        draw_maze(screen, maze)
        screen.blit(image, lerp_pixel(player_prev, player.position, (player_timer / ANIM_MS), ox, oy, size))
        screen.blit(blinky_image, lerp_pixel(red_ghost_prev, blinky.position, (ghost_timer / GHOST_MS), ox, oy, size))
        screen.blit(pinky_image, lerp_pixel(pink_ghost_prev, pinky.position, (ghost_timer / GHOST_MS), ox, oy, size))
        pygame.display.flip()
    pygame.quit()
    sys.exit(0)

main()