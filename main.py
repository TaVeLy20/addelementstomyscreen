import pygame

pygame.init()

wid, hei = 640, 480
screen = pygame.display.set_mode((wid, hei))
pygame.display.set_caption("my first game screen")

colorrect = (125, 20, 75)

rwid = 130
rhei = 100

xpos = (wid - rwid)/2
ypos = (hei - rhei)/2

colorfont = (75, 125, 20)

font = pygame.font.Font(None, 70)
text = font.render("hello world", True, colorfont)

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
           play = False 

    screen.fill((0,0,0))

    pygame.draw.rect(screen, colorrect, pygame.Rect(xpos, ypos, rwid, rhei))
    screen.blit(text, (150, 130))

    pygame.display.flip()


pygame.quit()