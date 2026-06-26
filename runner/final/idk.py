import pygame
pygame.init()

height = 750
width  = 1000


square  =  pygame.Surface((250,500), flags=5, depth=8)
sqaure_rect = square.get_rect(center = (500,375))

screen = pygame.display.set_mode((width,height))





while True:
    
    for event in pygame.event:
        if event.type  == pygame.QUIT:
            pygame.quit()

    screen.blit(square,sqaure_rect)

    pygame.display.update()

    








