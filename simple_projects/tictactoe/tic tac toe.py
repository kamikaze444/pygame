import random
import pygame

pygame.init()

screen_w = 300
screen_h = 300

screen =  pygame.display.set_mode((screen_w, screen_h))
pygame.display.set_caption(" titac toe")

line_w = 4
clicked = False
pos =(0,0)
player = 1
run = True
#colours
green = (0,255,0)
red = (255,0,0)

clock = pygame.time.Clock()

info = []
for x in range(3):
    row = [0]*3
    info.append(row)



def draw_grid():
    bg = (255,255,255)
    screen.fill(bg)
    grid = (0,0,0)
    for x in range(1,4):
        pygame.draw.line(screen,grid,(0,x*100), (screen_w, x*100 ), line_w)
        pygame.draw.line(screen,grid,(x*100,0), (x*100, screen_h),line_w)

def Menu():
    bg = (0,0,255)
    screen.fill(bg)
    pygame.draw.line(screen, green, (5,10), (200,200), line_w)



def draw_info():
    x_pos = 0
    for x in info:
        y_pos = 0
        for y in x:
            if y == 1:
                pygame.draw.line(screen, green, (x_pos * 100 + 5, y_pos * 100 + 5), (x_pos * 100 + 95, y_pos * 100 + 95), line_w)
                pygame.draw.line(screen, green, (x_pos * 100 + 5, y_pos * 100 + 95), (x_pos * 100 + 95, y_pos * 100 + 5), line_w)
            if y == -1:
                pygame.draw.circle(screen, red, (x_pos * 100 + 50, y_pos * 100 + 50), 45, line_w)
            y_pos += 1
        x_pos += 1

def check_win(): 
    global run
    #vertical
    for x in info:
        if x == [ 1,1,1]:
            print ("Crosses won")
            run = False
            return run
        elif x == [-1,-1,-1]:
            print ("Noughts won")
            run = False
            return   run
    #Horizontal
    check = []
    for n in info:
        for y in n:
            check.append(y)
    for n in range(3):
        if check[n] == 1 and check[n+3] == 1 and check[n+6] == 1:
            print("crosses won")
            run = False
            return run
        elif check[n] == -1 and check[n+3] == -1 and check[n+6] == -1:
            print ("Noughts won" )
            run = False
            return run
        return check
    
    # Diagonal
    



run = True
off =  False
while off == False:
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                off = True
            
            if event.type == pygame.MOUSEBUTTONDOWN and clicked == False:
                clicked = True
            if event.type == pygame.MOUSEBUTTONUP and clicked == True:
                clicked = False
                pos = pygame.mouse.get_pos()
                cell_x = pos[1] // 100
                cell_y = pos[0] // 100
                if info[cell_y][cell_x] == 0:
                    info[cell_y][cell_x] = player
                    player *= -1
        clock.tick(60)
        draw_grid()
        draw_info()
        check_win()
        pygame.display.update()

        print("""



    """,check_win())
  
        
    while run == False:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                off = True
        
        print("Here")
        
        Menu()

        pygame.display.update()



pygame.quit()


