import pygame, math
from settings import *
from pygame import Vector2

import player as pl
from map import drawMap


pygame.init()

running : bool = True

r = pygame.Rect(500, 500, 100, 100)
r2 = pygame.Rect(200, 200, 100, 100)

l = Vector2(900, 900)


def main():

    global running

    while running:

        CLOCK.tick(FPS)
        SCREEN.fill((0, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        pygame.draw.rect(SCREEN, WHITE, r, width=0)
        pygame.draw.rect(SCREEN, WHITE, r2, width=0)

        pygame.draw.line(SCREEN, WHITE, l, pygame.mouse.get_pos())

        if r.clipline(l, pygame.mouse.get_pos()):
            interPoints = r.clipline(l, pygame.mouse.get_pos())


            v0 = Vector2(l - Vector2(interPoints[0]))
            v1 = Vector2(l - Vector2(interPoints[1]))

            print(int(v0.length()), int(v1.length()))            

            point = interPoints[0] if int(v0.length()) < int(v1.length()) else interPoints[1]

            pygame.draw.circle(SCREEN, RED, point, 5, width=0)
        
        if r2.clipline(l, pygame.mouse.get_pos()):
            interPoints = r2.clipline(l, pygame.mouse.get_pos())


            v0 = Vector2(l - Vector2(interPoints[0]))
            v1 = Vector2(l - Vector2(interPoints[1]))

            print(int(v0.length()), int(v1.length()))            

            point = interPoints[0] if int(v0.length()) < int(v1.length()) else interPoints[1]

            pygame.draw.circle(SCREEN, RED, point, 5, width=0)
                    


        pygame.display.flip()


if __name__ == "__main__":
    main()

pygame.quit()