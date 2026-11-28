"""Alien sprite module for Alien Invasion."""

import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_settings, screen) -> None:
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        # Load alien.png from project root or build a procedural alien sprite
        try:
            loaded = pygame.image.load("alien.png").convert_alpha()
            self.image = pygame.transform.smoothscale(loaded, (52, 40))
        except pygame.error:
            self.image = self._build_fallback_alien()

        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store exact horizontal position
        self.x = float(self.rect.x)

    def _build_fallback_alien(self) -> pygame.Surface:
        """Create a pixel-style alien surface when alien.png is absent."""
        surf = pygame.Surface((52, 40), pygame.SRCALPHA)
        body = (75, 225, 115)
        dome = (170, 245, 255)
        eye = (20, 24, 38)

        pygame.draw.ellipse(surf, dome, pygame.Rect(15, 4, 22, 16))
        pygame.draw.ellipse(surf, body, pygame.Rect(4, 14, 44, 18))
        pygame.draw.rect(surf, eye, pygame.Rect(15, 21, 5, 5))
        pygame.draw.rect(surf, eye, pygame.Rect(32, 21, 5, 5))
        pygame.draw.line(surf, body, (14, 32), (10, 38), 3)
        pygame.draw.line(surf, body, (38, 32), (42, 38), 3)
        return surf

    def check_edges(self) -> bool:
        """Return True if alien is at the left or right edge of the screen."""
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def update(self) -> None:
        """Move the alien right or left."""
        self.x += self.ai_settings.alien_speed_factor * self.ai_settings.fleet_direction
        self.rect.x = int(self.x)

    def blitme(self) -> None:
        """Draw the alien at its current location."""
        self.screen.blit(self.image, self.rect)
