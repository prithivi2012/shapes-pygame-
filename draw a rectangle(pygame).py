import pygame
import sys
pygame.init()
hight = 800
width = 600
screen = pygame.display.set_mode((hight, width))
pygame.display.set_caption("Blue Rectangle")
clock = pygame.time.Clock()
left = 150
top = 100
Hight = 200
Width = 220
black = (0,0,0)
blue = (0,125,255)
green = (0,255,0)
red = (255,0,0)
while True:
    for event in pygame. event.get():
        if event.type == pygame. QUIT:
           pygame.quit()
           sys.exit()
    screen.fill(black)
    rect = pygame.Rect(left,top,Width,Hight)
    pygame.draw.rect(screen,blue,rect)
    pygame.draw.circle(screen,red,(500,450),20)
    pygame.draw.circle(screen,green,(500,400),20,5)
    pygame.display.flip()
    clock.tick(15)
