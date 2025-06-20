# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *


def main():
    print("Starting Asteroids!")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Create clock and dt veriable before game loop
    clock = pygame.time.Clock()
    dt = 0
    
    # Game loop
    while True:
        # Handle events first
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Then draw the game
        screen.fill("black")
        pygame.display.flip()
        # Control frame rate and calculate delta time
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
