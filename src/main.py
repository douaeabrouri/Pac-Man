from direction import Direction, TileMaze
from position import Position
from assets.pacman import Pacman

gamesIocns = {
    pacman: list = [
        "assets/pacman/1.png", "assets/pacman/2.png", "assets/pacman/3.png",
        "assets/pacman/4.png","assets/pacman/5.png", "assets/pacman/6.png",
        "assets/pacman/7.png", "assets/pacman/8.png",
    ],
}

def main():

    keys = {
        pygame.K_UP: Direction.UP,
        pygame.K_DOWN: Direction.DOWN,
        pygame.K_LEFT: Direction.LEFT,
        pygame.K_RIGHT: Direction.RIGHT,
    }

    