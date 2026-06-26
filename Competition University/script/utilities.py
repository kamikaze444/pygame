import pygame
import os
Base_image_path ="graphics/"
def load_img(path):
    img = pygame.image.load(Base_image_path + path).convert()
    img.set_colorkey((0,0,0))
    return img

def load_imgs(path, target_size=(16, 16)): 
    images = []
    for img_name in sorted(os.listdir(Base_image_path + path)):
        img = load_img(path + "/" + img_name)
        scaled_img = pygame.transform.scale(img, target_size)
        images.append(scaled_img)
    
    return images
