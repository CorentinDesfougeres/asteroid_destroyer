import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x :float, y :float, radius : float):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers) # type: ignore
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen :pygame.Surface):
        # must override
        pass

    def update(self, dt :int):
        # must override
        pass

    def collides_with(self, other :'CircleShape'):
        distance = self.position.distance_to(other.position)
        return distance < self.radius + other.radius