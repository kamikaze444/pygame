import os
import sys
import pygame
from settings import screen_height
from settings import screen_Width
from character import Tile
pygame.init()


class Game:
    def __init__(self):
        
        self.screen = pygame.display.set_mode((screen_Width,screen_height))
        pygame.display.set_caption("my game")
        self.clock = pygame.time.Clock()
        


        #Surfaces
        coords = [100,200]
        self.image = pygame.image.load("platformer/images_for_PP/guy1.png")
        self.rect = self.image.get_rect(topleft = coords    )
        self.movement = [False,False]
        self.image.set_colorkey("black")
        
        self.bg = pygame.image.load("platformer/images_for_PP/sky.png")
        
        self.collision = pygame.rect(50,50, 300, 50)



# test_tile = pygame.sprite.Group()
# test_tile.add(Tile((20,50),64))





    def run(self):

        run = True
        while run:
            #screen
            self.screen.blit(self.bg,(0,0))

                #Player movent
            self.screen.blit(self.image,self.rect)
            self.rect[1] += (self.movement[1]-self.movement[0])*5



            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.movement[0] = True
                    if event.key == pygame.K_DOWN:
                        self.movement [1]= True
                    
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_UP:
                        self.movement[0] = False
                    if event.key == pygame.K_DOWN:
                        self.movement[1]= False
                    
                if event.type == pygame.QUIT:
                    run = False
            

            #Player movent
            self.screen.blit(self.image,self.rect)
            self.rect[1] += (self.movement[1]-self.movement[0])*5

            
            
            pygame.display.update()
            self.clock.tick(60)


            
        pygame.quit()

#screen.blit(surface,pos)


Game().run()
 

