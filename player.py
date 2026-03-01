import pygame
from circleshape import CircleShape
from constants import *
from shot import Shot

class Player(CircleShape):
    def __init__(self, x :float, y :float):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 180 # in degrees from the positive y-axis, clockwise
        self.cooldown_timer = 0.0
    
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def rotate(self, dt: float):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    
    def shoot(self):
        if self.cooldown_timer > 0:
            return
        Shot(self.position[0], self.position[1], pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED)
        self.cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

    def update(self, dt :float):
        if self.cooldown_timer > 0:
            self.cooldown_timer -= dt
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_q]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_z]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
    
    def draw(self, screen):
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), width=LINE_WIDTH)