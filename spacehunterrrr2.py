import pygame #type.ignore
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen=pygame.display.set_mode(SCREEN_WIDTH,SCREEN_HEIGHT)
background=pygame.imageload("assets/background.black.png")
player_image=pygame.image.load(assets/pixel_ship_yellow)
player_image=pygame.transform.rotate(player_img.png)(-100)
class Player (pygame.sprite.Sprite)
def_init_(self):
    Super()_int_()
    self.original_image=player_image
    self.image=self.original_image
    self.rect=self.image.get_rect()
    self.rect.center=(SCREEN_WIDTH/12
