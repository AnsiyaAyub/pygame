import pygame
pygame.init()
screen = pygame.display.set_mode((1000,1000))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.draw.rect(screen,(0,123,255),pygame.Rect(30,30,60,100),3)
    pygame.display.flip()
