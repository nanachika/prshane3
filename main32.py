import pygame
import sys

pygame.init()

BLUE = (0, 0, 255)

screen = pygame.display.set_mode((1000, 800))
ellipse_rect = pygame.Rect(100, 100, 200, 100)
pygame.draw.ellipse(screen, BLUE, ellipse_rect)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.flip()

