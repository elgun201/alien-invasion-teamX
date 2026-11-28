"""Projectile module for Alien Invasion."""

import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """A class to manage bullets fired from the ship."""

    def __init__(self, ai_settings, screen, ship) -> None:
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.screen = screen

        # Create a bullet rect at (0, 0) and move it to top center of ship
        self.rect = pygame.Rect(
            0, 0, ai_settings.bullet_width, ai_settings.bullet_height
        )
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        # Store bullet's vertical position as a float
        self.y = float(self.rect.y)

        self.color = ai_settings.bullet_color
        self.speed_factor = ai_settings.bullet_speed_factor

    def update(self) -> None:
        """Move the bullet up the screen."""
        self.y -= self.speed_factor
        self.rect.y = int(self.y)

    def draw_bullet(self) -> None:
        """Draw the bullet to the screen."""
        pygame.draw.rect(self.screen, self.color, self.rect)
