import pygame, math
from settings import *

class Rect3D:

    def __init__(self, xPos) -> None:
        self.xPos = xPos
        self.width = RECT_WIDTH
        self.heigth = 0
        self.yPos = CENTER_LINE

        self.color = 255

        self.rect = pygame.Rect((self.xPos, self.yPos), (self.width, self.heigth))


    def map_range(self, x, in_min, in_max, out_min, out_max):
        return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

    def update(self, size):
        
        if size <= 0:

            self.heigth = 0
            self.yPos = CENTER_LINE // 4

            self.rect = pygame.Rect((self.xPos, self.yPos), (self.width, self.heigth))
            return

#---------OVO POPRAVITI--------------#
        self.yPos = 200 + size
        self.heigth = 680 - size * 2
#-----------------------------------#

        
        self.color = self.map_range(size, 0, RAY_LENGTH, 250, 2)

        self.rect = pygame.Rect((self.xPos, self.yPos), (self.width, self.heigth))


    def draw(self):
        pygame.draw.rect(SCREEN, (self.color, self.color, self.color), self.rect)


class Renderer3D:

    def __init__(self) -> None:
        self.rects = []

        rectXPos = WIDTH // 2

        for i in range(0, NUM_RECTS, 1):
            self.rects.append(Rect3D(rectXPos))
            rectXPos += RECT_WIDTH

    def update(self, distances):
        for i, j in zip(self.rects, distances):
            i.update(j)

    def drawRenderer(self):
        for i in self.rects:
            i.draw()