from circleshape import * 
from constants import *
from shot import Shot

class Player(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
		self.rotation = 0
		self.delay = 0

	def rotate(self, dt):
		self.rotation = self.rotation +  PLAYER_TURN_SPEED * dt

	def triangle(self):
    		forward = pygame.Vector2(0, 1).rotate(self.rotation)
    		right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
    		a = self.position + forward * self.radius
    		b = self.position - forward * self.radius - right
    		c = self.position - forward * self.radius + right
    		return [a, b, c]

	def move(self,dt):
		forward = pygame.Vector2(0, 1).rotate(self.rotation)
		self.position += forward * PLAYER_SPEED * dt
    	
	def update(self, dt):
		keys = pygame.key.get_pressed()
		self.delay -= dt
		if keys[pygame.K_a]:
			self.rotate(dt)
		if keys[pygame.K_d]:
			self.rotate(-dt)
		if keys[pygame.K_w]:
			self.move(dt)
		if keys[pygame.K_s]:
			self.move(-dt)

		if keys[pygame.K_SPACE]:
			if self.delay < 0:
				self.shoot()
			

	def shoot(self):
		shot = Shot(self.position.x, self.position.y)
		direction = pygame.Vector2(0, 1).rotate(self.rotation)
		shot.velocity = direction * PLAYER_SHOOT_SPEED
		self.delay = PLAYER_SHOOT_COOLDOWN		
		return shot
