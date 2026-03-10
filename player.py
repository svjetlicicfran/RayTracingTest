import pygame, math
from pygame import Vector2

from settings import * 
from ray import Ray
from map import m  

class Player:

    def __init__(self) -> None:
        self.speed: int = 7
        self.position: Vector2 = Vector2(WIDTH // 2 - 200, HEIGTH // 2)
        self.angle: int = 0
        self.radius: int = 20
        self.hitbox = 40
        self.boundingBox: pygame.Rect = pygame.Rect(self.position.x - 20, self.position.y - 20, self.hitbox, self.hitbox)
        self.rays = []

        angle : float = 0.025 * 30
        for i in range(0, NUM_RAYS, 1):
            self.rays.append(Ray(self.position, angle))
            angle -= .025

    def move(self):
        prevPos = self.position.copy()

        keys = pygame.key.get_pressed()

        move_x = 0
        move_y = 0

        if keys[pygame.K_w]:
            move_y = -self.speed
        if keys[pygame.K_s]:
            move_y = self.speed
        if keys[pygame.K_a]:
            move_x = -self.speed
        if keys[pygame.K_d]:
            move_x = self.speed


#------------COLLISION----------------#
        self.position.x += move_x
        self.updateBoundingBox()
        if self.checkCollision():
            self.position.x = prevPos.x  
        
        self.position.y += move_y
        self.updateBoundingBox()
        if self.checkCollision():
            self.position.y = prevPos.y  
#-------------------------------------#

        if keys[pygame.K_LEFT]:
            self.angle -= 0.1
            self.rotateRays(-0.1)
        if keys[pygame.K_RIGHT]:
            self.angle += 0.1
            self.rotateRays(0.1)

        self.updateRays()


    def updateBoundingBox(self):
        self.boundingBox = pygame.Rect(self.position.x - 20, self.position.y - 20, self.hitbox, self.hitbox)

    def checkCollision(self):
        for i in m:
            if i.colliderect(self.boundingBox):
                return True
        return False


#-------------RAY LOGIC------------#
    def updateRays(self):
        for i in self.rays:
            i.updateRay(self.position)
            
    def fishEyeFix(self, dist):
        correctgDist = []
        for i, j in zip(dist, self.rays):
            correctgDist.append(int(i * math.cos(j.angle - self.angle)))

        #print(correctgDist)

        return correctgDist

    def fishEyeFixDist(self):
        reyDistances = []
        for i in self.rays:    

            raw_dist = i.collideRay()
            #angle_diff = i.angle - self.angle
            
            angle_diff = i.angle - self.angle  # Not player angle!
            corrected_dist = raw_dist * math.cos(angle_diff)

            #corrected_dist = raw_dist * math.cos(angle_diff)

            reyDistances.append(corrected_dist)


            #print(angle_diff)

            #print( (self.angle * 180 / math.pi) % 360)
            #reyDistance.append(i.collideRay())

        return self.fishEyeFix(reyDistances)







    def getRayDistance(self):
        reyDistance = []
        for i in self.rays:    
            reyDistance.append(i.collideRay())

        return reyDistance

    def nonLinearFix(self, dist):
        correctgDist = []
        for i, j in zip(dist, self.rays):
            
            non_linear_scale = math.sqrt(1 + (i - j.angle) ** 2 / (j.angle ** 2))

            correctgDist.append(int(i * math.cos(j.angle - self.angle)) * non_linear_scale)

        return correctgDist


    def getNonLinearFix(self):
        reyDistance = []
        for i in self.rays:    
            reyDistance.append(i.collideRay())

        return self.nonLinearFix(reyDistance)

    def drawRays(self):
        for i in self.rays:
            i.drawRay()

    def rotateRays(self, angle : int):
        for i in self.rays:
            i.rotateRay(angle)
#-----------------------------------#


    def drawPlayer(self):
        pygame.draw.circle(SCREEN, WHITE, (int(self.position.x), int(self.position.y)), self.radius)
        self.drawRays()
        #pygame.draw.rect(SCREEN, RED, self.boundingBox, 1)

