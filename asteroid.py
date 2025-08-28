import random
import pygame
from constants import ASTEROID_MIN_RADIUS

from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    def draw(self, screen):
        tuple_center = (int(self.position.x), int(self.position.y))
        pygame.draw.circle(surface=screen, color=(255,255,255), center = tuple_center, radius=int(self.radius), width=2)
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            random_angle = random.uniform(20, 50)
            v1 = self.velocity.rotate(random_angle) * 1.2
            v2 = self.velocity.rotate(-random_angle) * 1.2
            
            a1 = Asteroid(self.position.x, self.position.y, new_radius)
            a1.velocity = v1

            a2 = Asteroid(self.position.x, self.position.y, new_radius)
            a2.velocity = v2
    
            
            
        
