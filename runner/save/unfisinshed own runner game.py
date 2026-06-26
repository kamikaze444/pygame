import os 
import pygame   

pygame.init()
#screen
screen = pygame.display.set_mode((1000,600))
pygame.display.set_caption("Evolved runner")
clock = pygame.time.Clock()


#background
sky = pygame.image.load
land = pygame.image.load
font =  pygame.font.Font("runner/font/Pixeltype.ttf", 50)
type_of_font = font.render("WHATEVER IS NEDDED", True,"Navy blue")


#characters
#player
player = pygame.image.load


#End loop
while True:
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()
            exit()
        
        
        #order of things put into the code matters when displaying 
        screen.fill("black")










                #collision detection

        #if player_rect.colliderect(cannon_rect):