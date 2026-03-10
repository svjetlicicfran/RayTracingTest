import pygame

from settings import *

#   11 x 12

world = ["xxxxxxxxxxx",
         "xoxxoooooox",
         "xoooxoxxoox",
         "xoooxooxxox",
         "xooxxxxxoox",
         "xxooxooxoox",
         "xoooxooooox",
         "xoxxooxxoox",
         "xoxooxxooox",
         "xoxoxxxooox",
         "xooooooooxx",
         "xxxxxxxxxxx",]

m = []

for i in range(len(world)):
    for j in range(len(world[i])):
        if world[i][j] == 'x':
            m.append(pygame.Rect((j * TILE, i * TILE), (TILE, TILE)))


def drawMap():
    for i in m:
        pygame.draw.rect(SCREEN, WHITE, i)