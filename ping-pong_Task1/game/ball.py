import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1

    def check_collision(self, player, ai):
        # Player paddle collision
        if self.velocity_x < 0 and self.rect().colliderect(player.rect()):
            self.x = player.rect().right  # place ball just outside paddle
            self.velocity_x *= -1

            # Optional: add some y-velocity variation based on hit position
            offset = (self.y + self.height/2) - (player.y + player.height/2)
            self.velocity_y += offset * 0.05

        # AI paddle collision
        elif self.velocity_x > 0 and self.rect().colliderect(ai.rect()):
            self.x = ai.rect().left - self.width
            self.velocity_x *= -1

            # Optional: add some y-velocity variation
            offset = (self.y + self.height/2) - (ai.y + ai.height/2)
            self.velocity_y += offset * 0.05

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
