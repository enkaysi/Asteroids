import sys
import pygame
import constants
import player
import asteroid
import asteroidfield
import shot
from logger import log_state, log_event

def main():
    pygame.init()
    timer = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    #Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (shots, updatable, drawable)

    p1 = player.Player(constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2, constants.PLAYER_RADIUS)
    asteroidfield.AsteroidField()
    open = True
    while open != False:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        updatable.update(dt)
        for a in asteroids:
            if a.collides_with(p1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(s)
                    a.split()
    
        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()
        timer.tick(60)
        dt = timer.tick(60)/1000


if __name__ == "__main__":
    main()
