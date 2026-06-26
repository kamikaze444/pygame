import pygame
pygame.init()

tiles = pygame.image.load("graphics/Tiles/tiles.png")
width, height = tiles.get_size()
display = pygame.display.set_mode((width, height))

# middle difference is 387-370
#starting height is 80
run = True
clock = pygame.time.Clock()

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # THIS IS THE MAGIC PART: Click the screen to see exactly where you are
            print(f"Mouse clicked at X: {event.pos[0]}, Y: {event.pos[1]}")

    display.blit(tiles,(0,0))
    pygame.display.update()
    clock.tick(30) 

pygame.quit()