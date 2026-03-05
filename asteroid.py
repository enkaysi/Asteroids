import pygame
import circleshape 
import constants
import random
from logger import log_event

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity*dt
    
    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius > constants.ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            s1vect = self.velocity.rotate(angle)
            s2vect = self.velocity.rotate(-angle)
            self.radius -= constants.ASTEROID_MIN_RADIUS
            s1 = Asteroid(self.position.x, self.position.y, self.radius)
            s2 = Asteroid(self.position.x, self.position.y, self.radius)
            s1.velocity = s1vect *1.2
            s2.velocity = s2vect *1.2
