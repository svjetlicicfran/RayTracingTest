import pygame

WIDTH : int = 1980
HEIGTH : int = 1080
SCREEN : pygame.display = pygame.display.set_mode((WIDTH, HEIGTH))

CLOCK : pygame.time.Clock = pygame.time.Clock()
FPS : int = 30


#-------MAP------#
TILE : int = 90
X_TILES : int = 11
Y_TILES : int = 12 


#------COLORS------#
WHITE = pygame.Color(255, 255, 255)
RED = pygame.Color(255, 0, 0)

#------RAYS-------#
RAY_LENGTH = 300
NUM_RAYS = 66

#-----3D RENDERERS-----#
NUM_RECTS = NUM_RAYS
RECT_WIDTH = WIDTH // 2 // NUM_RECTS  

print(RECT_WIDTH)

CENTER_LINE = HEIGTH // 2

