import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x :float, y :float, radius : float):
        super().__init__(x, y, radius)
    
    def update(self, dt :float):
        self.position += self.velocity * dt

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, width=LINE_WIDTH)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle_change = random.uniform(20, 50)
        direction_1 = self.velocity.rotate(angle_change)
        direction_2 = self.velocity.rotate(-angle_change)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        Asteroid(self.position[0], self.position[1], new_radius).velocity = direction_1 * ASTEROID_ACCELERATION_FACTOR
        Asteroid(self.position[0], self.position[1], new_radius).velocity = direction_2 * ASTEROID_ACCELERATION_FACTOR