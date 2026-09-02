import random
import time
from tile import Tile
from constants import GRID_SIZE

class Board:
    def __init__(self):
        self.tiles = {}
        self.reset()

    def reset(self):
        self.tiles.clear()
        self.add_random(); self.add_random()

    def snapshot(self):
        return {key: tile.copy() for key, tile in self.tiles.items()}

    def restore(self, state):
        self.tiles = {key: tile.copy() for key, tile in state.items()}

    def add_random(self):
        empty = [(row, col) for row in range(GRID_SIZE) for col in range(GRID_SIZE)
                 if (row, col) not in self.tiles]
        if empty:
            row, col = random.choice(empty)
            self.tiles[(row, col)] = Tile(random.choice((2, 2, 2, 4)), row, col, time.monotonic())

    def can_move(self):
        if len(self.tiles) < GRID_SIZE * GRID_SIZE:
            return True
        for tile in self.tiles.values():
            for row, col in ((tile.row + 1, tile.col), (tile.row, tile.col + 1)):
                other = self.tiles.get((row, col))
                if other and other.value == tile.value:
                    return True
        return False

    def move(self, direction):
        lines = range(GRID_SIZE) if direction in ("left", "up") else range(GRID_SIZE - 1, -1, -1)
        changed, gained = False, 0
        result = {}
        for line in lines:
            positions = [(line, i) if direction in ("left", "right") else (i, line)
                         for i in range(GRID_SIZE)]
            if direction in ("right", "down"):
                positions.reverse()
            source = [self.tiles[pos] for pos in positions if pos in self.tiles]
            merged_values = []
            merged_flags = []
            for tile in source:
                if merged_values and merged_values[-1] == tile.value and not merged_flags[-1]:
                    merged_values[-1] *= 2
                    merged_flags[-1] = True
                    gained += merged_values[-1]
                else:
                    merged_values.append(tile.value)
                    merged_flags.append(False)

            for index, value in enumerate(merged_values):
                row, col = positions[index]
                original = source[index] if index < len(source) else None
                moved = original.copy() if original else Tile(value, row, col, time.monotonic())
                moved.value = value
                moved.row, moved.col = row, col
                if value != (original.value if original else value) or (original and (original.row, original.col) != (row, col)):
                    changed = True
                if value != (original.value if original else value):
                    moved.born = time.monotonic()
                result[(row, col)] = moved
        self.tiles = result
        if changed: self.add_random()
        return changed, gained
