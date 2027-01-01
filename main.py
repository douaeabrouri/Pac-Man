from src.direction import Direction
from src.tilemaze import TileMaze
from src.position import Position
from draw import generate_maze, build_tiles, draw_pellets, MAZE_H, MAZE_W
from src.ghosts import  GhostState
import sys
from src.ghosts import Blinky, Pinky, Clyde, Inky
from src.player import Player
from constants import WIDTH, HEIGHT, GAMES_FRAMES , ANGLE, FRAMES_DIR, ANIM_MS, BLACK
from helper_function import too_close, lerp_cell, lerp_pixel
import pygame
from draw import game_over, get_player_spawn, get_level_seed, draw_walls
from helper_function import FrameClock
from pellets import initialize_pellets, consume_pellet


def play_level(
    config: dict, level: dict, 
    seed: int, lives: int, 
    score: int, screen, clock
    ) -> tuple[str, int, int]:
    maze = generate_maze(level["width"], level["height"], seed)
    tiles = build_tiles(maze)
    tile_maze = TileMaze(tiles)
    maze_corners = tile_maze.corners()
    th, tw = len(tiles), len(tiles[0])
    # size = min(WIDTH // tw, HEIGHT // th)
    # ox = (WIDTH - size * tw) // 2
    # oy = (HEIGHT - size * th) // 2
    width, height = screen.get_size()

    size = min(width // tw, height // th)
    ox = (width - size * tw) // 2
    oy = (height - size * th) // 2
    #
    keys = {
        pygame.K_UP: Direction.UP,
        pygame.K_DOWN: Direction.DOWN,
        pygame.K_LEFT: Direction.LEFT,
        pygame.K_RIGHT: Direction.RIGHT,
    }
    scare_image = pygame.transform.scale(
        pygame.image.load(FRAMES_DIR / "scare_ghost" / "scare.png").convert_alpha(),
        (size, size),
    )

    player_images = [
        pygame.transform.scale(
            pygame.image.load(FRAMES_DIR/path).convert_alpha(), (size, size))
        for path in GAMES_FRAMES["pacman"]
    ]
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
    eaten_images = {
        direction: [
            pygame.transform.scale(
                pygame.image.load(FRAMES_DIR / path).convert_alpha(), (size, size))
            for path in paths
        ]
        for direction, paths in GAMES_FRAMES["eaten_ghost"].items()
    }
    player = Player(get_player_spawn(tile_maze), score=score, lives=lives)
    pacgums, super_pacgums = initialize_pellets(tile_maze, player.position)

    blinky = Blinky(maze_corners[0], corner=maze_corners[0])
    pinky = Pinky(maze_corners[1], corner=maze_corners[1])
    inky = Inky(maze_corners[2], corner=maze_corners[2], blinky=blinky)
    clyde = Clyde(maze_corners[3], corner=maze_corners[3])
    ghosts = [blinky, pinky, inky, clyde]
    ghost_images = {
        blinky: blinky_images,
        pinky: pinky_images,
        inky: inky_images,
        clyde: clyde_images,
    }
    edible_timer = 0
    frame = 0
    EDIBLE_MS = 7000
    FLASH_MS = 2000
    player_timer = 0
    death_timer = 0
    current_frame = 0
    ghost_timer = {g: 0 for g in ghosts}
    ghost_prev = {g:g.position for g in ghosts}
    ghost_frame = {g: 0 for g in ghosts}
    player_prev = player.position
    running = True
    paused = False
    player_dying = False

    maze_background = pygame.Surface(screen.get_size())
    maze_background.fill(BLACK)
    draw_walls(maze_background, tiles, size, ox, oy)

    clock.reset()
    while running:
        dt = clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    break
                if event.key == pygame.K_SPACE:
                    paused = not paused
                    continue

                key = keys.get(event.key, None)
                if key == None :
                    continue 
                player.set_direction(key)

        if not paused:
            if player_dying:
                death_timer += dt
                if death_timer >= 1000:
                    player.reset()
                    player_prev = player.position
                    for gh in ghosts:
                        gh.reset()
                        ghost_prev[gh] = gh.position
                        ghost_frame[gh] = 0
                    player_timer = 0
                    ghost_timer[g] = 0
                    death_timer = 0
                    player_dying = False
            else:
                if edible_timer > 0:
                    edible_timer -= dt
                    if edible_timer <= 0:
                        edible_timer = 0
                        for g in ghosts:
                            g.make_normal()
                        
                player_timer += dt
                if player_timer >= ANIM_MS:
                    player_timer -= ANIM_MS
                    player_prev = player.position
                    player.step(tile_maze)
                    if consume_pellet(player.position, pacgums):
                        player.add_score(config["points_per_pacgum"])
                    if consume_pellet(player.position, super_pacgums):
                        player.add_score(config["points_per_super_pacgum"])
                        edible_timer = EDIBLE_MS
                        for g in ghosts:
                            if g.state == GhostState.NORMAL:
                                g.make_edible()
                    current_frame = (current_frame + 1) % len(player_images)
                image = player_images[current_frame]
                
                for g in ghosts:
                    ghost_timer[g] += dt
                    if ghost_timer[g] >= g.step_ms():
                        ghost_timer[g] -= g.step_ms()
                        ghost_prev[g] = g.position
                        g.step(tile_maze, player)
                        ghost_frame[g] = (ghost_frame[g] + 1) % 2
                player_cell = lerp_cell(player_prev, player.position, player_timer / ANIM_MS)
                for g in ghosts:
                    if too_close(player_cell, lerp_cell(ghost_prev[g], g.position, min(ghost_timer[g] / g.step_ms(), 1.0))):
                        if g.state == GhostState.NORMAL:
                            # soundmanager.play("fail")
                            player_dying = True
                            player.lives -= 1
                            print(player.lives)
                            print(player.is_dead())
                            if player.is_dead():
                                player.game_over = True
                            death_timer = 0
                            break
                        elif g.state == GhostState.EDIBLE:
                            player.add_score(config["points_per_ghost"])
                            print(player.score)
                            g.get_eaten()
            if player.direction == Direction.LEFT:
                image = pygame.transform.flip(image, True, False)
            elif player.direction is not None:
                image = pygame.transform.rotate(
                    image,
                    ANGLE[player.direction]
                )
            # draw_maze(screen, tiles)
            screen.blit(maze_background, (0, 0))
            draw_pellets(screen, pacgums, super_pacgums, size, ox, oy)
            if player.game_over:
                game_over(screen, width, height, player.game_over)
                return ("game_over", player.score, player.lives)
            
            if not pacgums and not super_pacgums:
                return ("completed", player.score, player.lives)
            
            screen.blit(image, lerp_pixel(player_prev, player.position, (player_timer / ANIM_MS), ox, oy, size))
            for g in ghosts:
                frame = ghost_frame[g] % 2
                img = ghost_images[g][g.direction][frame]
                if g.state == GhostState.EDIBLE:
                    img = scare_image
                elif g.state == GhostState.EATEN:
                    img = eaten_images[g.direction][frame]
                pos = lerp_pixel(ghost_prev[g], g.position, min(ghost_timer[g] / g.step_ms(), 1.0), ox, oy, size)
                screen.blit(img, pos)
            pygame.display.flip()

    return ("quit", player.score, player.lives)


def show_game_over(screen, clock):
    running = True
    width, height = screen.get_size()
    game_over(screen, width, height, True)
    pygame.display.flip()
    while running:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    break


def main(config: dict):
    pygame.init()
    # pygame.mixer.init()
    # soundmanager = SoundManager()
    # screen = pygame.display.set_mode((WIDTH, HEIGHT))
    desktop_w, desktop_h = pygame.display.get_desktop_sizes()[0]

    scale = min(
        1,
        desktop_w * 0.85 / WIDTH,
        desktop_h * 0.85 / HEIGHT
    )

    screen = pygame.display.set_mode(
        (int(WIDTH * scale), int(HEIGHT * scale))
    )
    #end
    pygame.display.set_caption("Pac-Man")
    clock = FrameClock()

    lives = config["lives"]
    score = 0
    for level in config["levels"]:
        seed = get_level_seed(config, level["level"])
        state, score, lives = play_level(config, level, seed, lives, score, screen, clock)
        print(state, score, lives)
        if state == "completed":
            continue
        if state == "game_over":
            show_game_over(screen, clock)
        if state == "quit" or lives == 0:
            break
    else:
        print("victory")
    pygame.quit()
    sys.exit(0)

# main()
import sys
from config import parser
from pathlib import Path
from config import validate_config

def load_configuration():
    if len(sys.argv) != 2:
        print("Usage error: the project should be run as follow: python main.py config.json")
        return None
    if Path(sys.argv[1]).suffix != ".json":
        print("The file path is not a json file")
        return None
    configuration = parser(sys.argv[1])
    if configuration is not None:
        return validate_config(configuration)

configuration = load_configuration()
if configuration is not None:
    # print(configuration)
    main(configuration)