from script.entities import Physics
from script.tile_map import Tiles
from script.utilities import load_img, load_imgs

import pygame
import os

pygame.init()

class Game:
    def __init__(self):
        #screen

         
        self.screen = pygame.display.set_mode((640,480))
        pygame.display.set_caption("Competition")
        self.rect = pygame.Surface((320,240))
        self.clock = pygame.time.Clock()
        #pygame.transform.scale(load_img("Player/player_walk_1.png"),(200,200))

        self.assets = {
            "player":pygame.transform.smoothscale(load_img("Player/backup/guy1.png"),(16,12)),
            "grass":load_imgs("Tiles/Grass"),
            "stone": load_imgs("Tiles/Stone"),

        }

        self.tilemap = Tiles(self, tile_size=16)

        #Player
        self.player = Physics(self,"player",(50,10),(10,10))
        self.movement = [False,False]


        
        

    def run(self):
        run = True
        while run:
            
            
            #screen
            self.rect.fill("light blue")
            self.tilemap.render(self.rect)

            #player
            #self.screen.blit(self.can,self.rect_can)
            #Movement right is postive Left is negative
            #self.rect_can.x += (self.movement[0] - self.movement[1]) * 10

            self.player.update(((self.movement[0]-self.movement[1]) , 0) )
            self.player.render(self.rect)


            print(self.tilemap.tiles_around(self.player.pos))

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        self.movement[0] = True
                    
                    if event.key == pygame.K_LEFT:
                        self.movement[1] = True
                
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_RIGHT:
                        self.movement[0] = False
                    
                    if event.key == pygame.K_LEFT:
                        self.movement[1] = False
            
                if event.type == pygame.QUIT:
                    run = False
                
                        

                
            #background
            self.screen.blit(pygame.transform.scale(self.rect,self.screen.get_size()),(0,0))
            pygame.display.update()
            self.clock.tick(60)



        pygame.quit()

Game().run()