from src.tilemaze import TileMaze
from src.position import Position

def initialize_pellets(tilemaze, player_spawm) -> tuple[set, set]:
    pacgums = set()
    super_pacgums = set()
    for corner in tilemaze.corners():
        if not tilemaze.is_wall(corner) and corner != player_spawm:
            super_pacgums.add(corner)
    for y in range(tilemaze.rows):
        for x in range(tilemaze.columns):
            position = Position(y, x)
            if not tilemaze.is_wall(position) and position != player_spawm and position not in super_pacgums:
                pacgums.add(position
                            )
    return (pacgums, super_pacgums)

def consume_pellet(position: Position, pellets: set) -> bool:
    if position in pellets:
        pellets.remove(position)
        return True
    return False

