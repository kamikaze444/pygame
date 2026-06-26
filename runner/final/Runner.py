import os 
import pygame
import sys 
import random
pygame.init()

#size of screen 
screen_height = 1000
screen_width = 1500

#displaying screen
window = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()

#score

def time():
    time = int((pygame.time.get_ticks()- start_time)/1000)
    score_surf = da_font.render(str(time), True, "brown")
    score_rect = score_surf.get_rect(center = (750,100))
    window.blit(score_surf, score_rect)
    return time

score = 0
start_time = 0

def enemie_movement(enemie_list):
    if enemie_list:
        for enemy_rect in enemie_list:
            enemy_rect.x -= 20

            if enemy_rect.bottom == 750:
                window.blit(scale_cannon,enemy_rect)
            else:
                window.blit(fly_surf,enemy_rect)

        enemie_list = [alive for alive in enemie_list if alive.x >= -50]

        return enemie_list
    else:
        return []
    
def collision(player, enemies):
    if enemies:
        for e_rects in enemies:
            if player.colliderect(e_rects):
                return False
    
    return True

def player_animation():
    global scale_player , player_index
    if player_rect.bottom < 720:
        scale_player = pygame.transform.scale_by(player_jump,(1.5,1.5))
    else:
        player_index += 0.1
        if player_index >= len(player_walk_list):
            player_index = 0
        scale_player = pygame. transform.scale_by(player_walk_list[int(player_index)], (1.5,1.5))
        

def enemie_animation():
    pass

#Font

da_font = pygame.font.Font("final/font/Pixeltype.ttf", 75)
surface_font =  da_font.render("My game", True,"blue", )
rect_font = surface_font.get_rect(center = (750,200))

#background
ground = pygame.image.load("final/graphics/ground.png").convert_alpha()
transformed_ground = pygame.transform.scale(ground, (1500,250))

sky = pygame.image.load("final/graphics/Sky.png").convert_alpha()
transformed_sky = pygame.transform.scale( sky, (1500, 750))

#sprites in game

# enemies
cannon_1 = pygame.image.load("final/graphics/snail/cannon_1.png").convert_alpha()


scale_cannon = pygame.transform.scale_by(cannon_1,(2,2))


fly = pygame.image.load("final/graphics/Fly/Fly1.png").convert_alpha()
fly_surf = pygame.transform.scale_by(fly,(1.5,1.5))

enemy_rect_list = []


# characters

player_1  = pygame.image.load("final/graphics/Player/player_walk_1.png").convert_alpha()
player_2 = pygame.image.load("final/graphics/Player/player_walk_2.png").convert_alpha()
player_walk_list  = [player_1, player_2]
player_index = 0
player = player_walk_list[player_index]

player_jump = pygame.image.load("final/graphics/Player/jump.png").convert_alpha()

scale_player =pygame.transform.scale_by(player,(1.5,1.5))
player_rect = scale_player.get_rect(midbottom = (300,750))
play_grav = 5

# sprites in menu 

player_stand = pygame.image.load("final/graphics/Player/player_stand.png").convert_alpha()
menu_player = pygame.transform.scale_by(player_stand, 5)
rect_stand = menu_player.get_rect(center = (750, 500))


#font in menu
title = da_font.render("Runner", True,"blue", )
title_rect = title.get_rect(center = (750,200))

instructions_message = da_font.render("Press space to start game!!",True, "blue")
instructions_rect = instructions_message.get_rect(center = (750, 750))


# timer for enemie spawn 
timer_time = 1000
enemie_timer = pygame.event.custom_type()
pygame.time.set_timer(enemie_timer, timer_time)


run = False

#game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


        if run:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player_rect.bottom == 750:
                    play_grav = -30
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.mouse.get_pressed() == (1,0,0) and player_rect.bottom == 750:
                    play_grav = -30


            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s and player_rect.bottom != 750:
                    play_grav += 40

            if event.type == enemie_timer:

                choose = random.random()
                if choose >=  0.5:
                    choose = 1 
                else:
                    choose = 0

                if choose == 1:
                    enemy_rect_list.append(scale_cannon.get_rect(midbottom = (random.randint(1500,1800),750)))

                else:
                    enemy_rect_list.append(fly_surf.get_rect(midbottom = (random.randint(1500,1800),500)))
                
                pygame.time.set_timer(enemie_timer, timer_time)
                if score % 5 == 0:
                    timer_time -= 5
                
                



        else: 
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    run = True
                    start_time = pygame.time.get_ticks()
                    move = 10
                    timer_time = 1000

    if run:
        window.fill((173,216,230))
        window.blit(transformed_ground,(0,750))
        window.blit(transformed_sky,(0,0))
        

        #score
        score = time()
        

        #window.blit(surface_font,rect_font)
        window.blit(scale_player, player_rect)
        player_animation()
        

        #enemie movement 
        enemy_rect_list = enemie_movement(enemy_rect_list)

        #collisions
        run = collision(player_rect, enemy_rect_list)

        #gravity
        play_grav += 1
        player_rect.y += play_grav
        if player_rect.bottom >= 750:
            player_rect.bottom = 750
        
        

    else:
        window.fill("light blue")
        score_menu =  da_font.render(f"Score:  {int(score)}", True, "dark blue")
        score_menu_rect =  score_menu.get_rect(center = (750,750))        
        window.blit(menu_player, rect_stand)
        window.blit(title, title_rect)
          
        if score == 0:    
            window.blit(instructions_message, instructions_rect)
        else:
            window.blit(score_menu, score_menu_rect)

        enemy_rect_list.clear()
        player_rect.bottom = 750
        
        play_grav += 40


    pygame.display.update()
    clock.tick(60)
