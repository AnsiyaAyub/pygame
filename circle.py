import pygame
pygame.init()

screen = pygame.display.set_mode((2000,1000))

while True:
    for event in pygame.event.get():
        if pygame.event == pygame.QUIT:
            pygame.quit()
    pygame.draw.circle(screen,(100,100,100),(30,30),50)
    pygame.draw.circle(screen,(100,100,100),(-30,-30),50,3)
    pygame.display.flip()