import pygame
from pygame import Vector2

import math

from settings import *
from map import m


class Ray:

    def __init__(self, startPos, angle : int) -> None:
        self.angle = angle
        self.startPos = Vector2(startPos)
        self.endPos = Vector2(self.startPos.x + RAY_LENGTH * math.cos(self.angle), self.startPos.y + RAY_LENGTH * math.sin(self.angle))
    
  
    def updateRay(self, newPos : Vector2):
        self.startPos = newPos
        self.endPos = Vector2(self.startPos.x + RAY_LENGTH * math.cos(self.angle), self.startPos.y + RAY_LENGTH * math.sin(self.angle))


    def rotateRay(self, newAngle : int):
        self.angle += newAngle
        self.endPos = Vector2((self.startPos.x + RAY_LENGTH * math.cos(newAngle), self.startPos.y + RAY_LENGTH * math.sin(newAngle)))


    def collideRay(self):
        points = []
        for i in m:
            if i.clipline(self.startPos, self.endPos):
                interPoints = i.clipline(self.startPos, self.endPos)
                points.append(interPoints[0])
                points.append(interPoints[1])
        
        lengths = list(map(self.getLength, points))
        
        if lengths:
            minLength = min(lengths)
            pointLength = dict(zip(lengths, points))
            pygame.draw.circle(SCREEN, RED, pointLength[minLength], 5, width=0)
            
            return minLength

        return -1

    
    def getLength(self, point : tuple):
        return int(Vector2(self.startPos - point).length())

    def drawRay(self):
        pygame.draw.line(SCREEN, WHITE, self.startPos, self.endPos)