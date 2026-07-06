from settings import *

class Tile:
    def __init__(self,terrain):
        self.terrain = terrain





class World:
    def __init__(self):
        self.tiles = []

    def tile_generation(self):
        for y in range(SCREEN_HEIGHT):
            row = []
            for x in range(SCREEN_WIDTH):
                row.append(Tile("grass"))
            self.tiles.append(row)

wrld = World()
print(wrld.tiles)