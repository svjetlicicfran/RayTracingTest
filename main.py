import pygame, math
from settings import *

import player as pl
from map import drawMap
from renderer import Renderer3D

pygame.init()

running : bool = True
player = pl.Player()

render = Renderer3D()

def main():

    global running

    while running:

        CLOCK.tick(FPS)
        SCREEN.fill((0, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        drawMap()
        player.move()
        player.drawPlayer()    
        
        render.update(player.fishEyeFixDist())
        render.drawRenderer()

        pygame.display.flip()


if __name__ == "__main__":
    main()

pygame.quit()