"""Player ship module for Alien Invasion."""

import pygame
from pygame.sprite import Sprite


class Ship(Sprite):
    """A class to represent the player's spaceship."""

    def __init__(self, ai_settings, screen) -> None:
        """Initialize the ship and set its starting position."""
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings
        self.screen_rect = screen.get_rect()

        # Load ship.png from project root or build a procedural spaceship sprite
        try:
            loaded = pygame.image.load("ship.png").convert_alpha()
            self.image = pygame.transform.smoothscale(loaded, (64, 52))
        except pygame.error:
            self.image = self._build_fallback_ship()

        self.rect = self.image.get_rect()

        # Start each new ship at the bottom center of the screen
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        # Store exact horizontal center for smooth movement
        self.center = float(self.rect.centerx)

        # Movement flags
        self.moving_right = False
        self.moving_left = False

    def _build_fallback_ship(self) -> pygame.Surface:
        """Create a crisp pixel-style spaceship surface when ship.png is absent."""
        surf = pygame.Surface((64, 52), pygame.SRCALPHA)
        hull = (225, 232, 245)
        wing = (220, 65, 65)
        cockpit = (80, 210, 255)
        flame = (255, 165, 30)

        pygame.draw.polygon(surf, hull, [(32, 4), (44, 24), (44, 42), (20, 42), (20, 24)])
        pygame.draw.polygon(surf, wing, [(20, 26), (4, 42), (20, 42)])
        pygame.draw.polygon(surf, wing, [(44, 26), (60, 42), (44, 42)])
        pygame.draw.rect(surf, cockpit, pygame.Rect(27, 16, 10, 10), border_radius=3)
        pygame.draw.polygon(surf, flame, [(25, 42), (32, 51), (39, 42)])
        return surf

    def center_ship(self) -> None:
        """Center the ship on the bottom of the screen."""
        self.center = float(self.screen_rect.centerx)
        self.rect.centerx = self.screen_rect.centerx

    def update(self) -> None:
        """Update the ship's position based on movement flags."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor

        self.rect.centerx = int(self.center)

    def blitme(self) -> None:
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)
