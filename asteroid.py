import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x :float, y :float, radius : float):
        super().__init__(x, y, radius)
    
    def update(self, dt :float):
        self.position += self.velocity * dt

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, width=LINE_WIDTH)