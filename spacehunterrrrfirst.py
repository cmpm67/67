import pygame #type.ignore
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen=pygame.display.set_mode(SCREEN_WIDTH,SCREEN_HEIGHT)
background=pygame.imageload("assets/background.black.png")
BG=pygame.transform.scale(background(SCREEN_WIDTH, SCREEN_HEIGHT))
def main():
    pygame.display.set_caption("Space Hunter")
    Clock=pygame.time.clock()
    running=True
    while running:

        screen.blit(BG, (0,0))

        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
            pygame.display.update()
            clock.tick(60)
            pygame.quit
            if__name__=="__main__"
            main ()
