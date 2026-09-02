from dataclasses import dataclass

@dataclass
class Tile:
    value: int
    row: int
    col: int
    born: float = 1.0
    scale: float = 1.0

    def copy(self):
        return Tile(self.value, self.row, self.col, self.born, self.scale)
