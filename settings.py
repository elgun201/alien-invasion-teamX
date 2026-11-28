"""Configuration settings for the Alien Invasion game."""


class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self) -> None:
        """Initialize the game's static settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (20, 24, 38)

        # Ship settings
        self.ship_speed_factor = 6.0
        self.ship_limit = 3

        # Bullet settings
        self.bullet_speed_factor = 9.0
        self.bullet_width = 4
        self.bullet_height = 16
        self.bullet_color = (255, 220, 70)
        self.bullets_allowed = 4

        # Alien fleet settings
        self.alien_speed_factor = 1.5
        self.fleet_drop_speed = 12
        self.fleet_direction = 1  # 1 = right, -1 = left
