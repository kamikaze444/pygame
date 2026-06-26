NEIGHBOUR_OFFSET = [(-1,0),(-1,-1),(-1,1),(1,-1),(1,0),(1,1),(0,0),(0,1),(0,-1)] #3*3 Tiles nearby 


class Tiles:
    def __init__(self,game,tile_size =16):
        self.game =game
        self.tile_size = tile_size
        #tiles on a square grid, physics works here
        self.tilemap = {}
        #tiles that don't line up with the grid , no physics works here
        self.offgrid_tiles = []
        

        for i in range(10):
            self.tilemap[str(3+i)+";10"] = {"type":"grass","variant":1,"pos": (3+i,10)}
            self.tilemap["10;"+str(5+i)] = {"type":"stone","variant":1,"pos": (10,5+i)}

    def tiles_around(self,pos):
        tiles =[]
        tile_location = (int(pos[0]//self.tile_size),int(pos[1]//self.tile_size))
        for offset in NEIGHBOUR_OFFSET:
            check_location = str(tile_location[0]+offset[0])+ ";"+ str(tile_location[1]+offset[1])
            if check_location in self.tilemap:
                tiles.append(self.tilemap[check_location])
        
        return tiles

    def render(self,surf):
        for tile in self.offgrid_tiles:
            surf.blit(self.game.assets[tile["type"]][tile["variant"]],tile["pos"])

        for location in self.tilemap:
            tile = self.tilemap[location]
            surf.blit(self.game.assets[tile["type"]][tile["variant"]],(tile["pos"][0] * self.tile_size, tile["pos"][1]*self.tile_size))