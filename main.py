import pygame, sys
from constants import *
from player import *
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

def main():
	pygame.init()
	pygame.font.init()
	font = pygame.font.SysFont("Arial", 36)
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	Shot.containers = (shots, updatable, drawable)
	AsteroidField.containers = updatable
	asteroid_field = AsteroidField() 
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	clock.tick(60)
	player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, PLAYER_RADIUS)
	print("Starting Asteroids!")
	print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
	while True:
		dt = clock.tick(60)/1000
		updatable.update(dt)
		for asteroid in asteroids:
			if player.collision(asteroid):
				text = font.render("Game Over!",True,(255,255,255))
				screen.blit(text, (50,50))
				pygame.display.flip()
				pygame.time.delay(2000)
				pygame.quit()

		for asteroid in asteroids:
			for shot in shots:
				if shot.collision(asteroid):
					asteroid.split()
					shot.kill()
					asteroid.kill()

		for sprite in drawable:
			sprite.draw(screen)
				
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill([0, 0, 0])
		for sprite in drawable:
	                sprite.draw(screen)
		pygame.display.flip()

if __name__ == "__main__":
    main()
