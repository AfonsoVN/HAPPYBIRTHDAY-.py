import pygame,sys
from pygame.locals import QUIT

import time
pygame.init()

WIDTH = 600
HEIGHT = 600

display_surface=pygame.display.set_mode((WIDTH,HEIGHT))
img=pygame.image.load("Birthday cake.jpg")
image = pygame.transform.scale(img, (WIDTH,HEIGHT))
img2=pygame.image.load("Happy birthday note.jpg")
imag2 = pygame.transform.scale(img2, (WIDTH,HEIGHT))
img3=pygame.image.load("Happy Birthday to all of us!.jpg")
imag3 = pygame.transform.scale(img3, (WIDTH,HEIGHT))

screen= pygame.display.set_mode((500,500))
pygame.display.set_caption("My Screen")

screen.fill("Purple")


while True:

    font=pygame.font.SysFont("Times New Roman",72)
    text=font.render("Happy",True,(0,0,0))
    text2=font.render("Birthday",True,(0,0,0))
    display_surface.fill((255,255,255))
    display_surface.blit(image,(0,0))
    display_surface.blit(text,(210,180))
    display_surface.blit(text2,(180,264))
    pygame.display.update()
    time.sleep(2)
    text3=font.render("Happy Birthday To You",True,(0,1,0))
    display_surface.fill((255,255,255))
    display_surface.blit(imag2,(0,0))
    display_surface.blit(text3,(210,180))
    pygame.display.update()
    time.sleep(2)
    text4=font.render("Happy Birthday To You",True,(0,1,0))
    display_surface.fill((255,255,255))
    display_surface.blit(imag3,(0,0))
    display_surface.blit(text4,(210,180))
    pygame.display.update()
    time.sleep(2)


    
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
