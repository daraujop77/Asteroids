import pygame
import random
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
	def __init_(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
		pygame.draw.circle(
			screen,
			"white",
			(int(self.position.x), int(self.position.y)),
			self.radius,
			2
		)

	def split(self):
		if self.radius <= ASTEROID_MIN_RADIUS:
			return []
		
		splitRad = self.radius - ASTEROID_MIN_RADIUS
		random_angle = random.uniform(20, 50)
		
		newvel1 = self.velocity.rotate(random_angle) * 1.2
		newvel2 = self.velocity.rotate(-random_angle) * 1.2

		from asteroid import Asteroid
		aste1 = Asteroid(self.position.x, self.position.y, splitRad)
		aste1.velocity = self.velocity.rotate(random_angle) * 1.2
		aste2 = Asteroid(self.position.x, self.position.y, splitRad)
		aste2.velocity = self.velocity.rotate(-random_angle) * 1.2

		return [aste1, aste2]

	def update(self, dt):
		self.position += self.velocity * dt
