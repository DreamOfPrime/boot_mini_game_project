# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
import sys
import random

from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids!")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Create clock and dt veriable before game loop
    
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable,asteroids)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)
    
    asteroid_field = AsteroidField()
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    dt = 0

    # Game loop
    while True:
        # Handle events first
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Then draw the game
        screen.fill("black")
        updatable.update(dt)
    # python
        for asteroid in asteroids:
            print("checking", player.position, asteroid.position, player.radius, asteroid.radius)
            if player.collides_with(asteroid):
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    asteroid.split()
                    shot.kill()
        #for shot place
        
        
        
        for obj in drawable:
            obj.draw(screen)
        
        pygame.display.flip()
        # Control frame rate and calculate delta time
        dt = clock.tick(60) / 1000
        
    
    

if __name__ == "__main__":
    main()
