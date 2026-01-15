import pygame
from constants import *
from circleshape import *
from logger import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        baby1_velocity = self.velocity.rotate(random.uniform(20, 50))
        baby2_velocity = self.velocity.rotate(random.uniform(-50, -20))
        baby_radius = self.radius - ASTEROID_MIN_RADIUS

        baby1 = Asteroid(self.position[0], self.position[1], baby_radius)
        baby2 = Asteroid(self.position[0], self.position[1], baby_radius)

        baby1.velocity = baby1_velocity * 1.2
        baby2.velocity = baby2_velocity * 1.2
