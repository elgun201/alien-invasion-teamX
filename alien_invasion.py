"""Main entry point for the Alien Invasion game."""

import pygame
from pygame.sprite import Group

from button import Button
from game_stats import GameStats
from settings import Settings
from ship import Ship
import game_functions as gf


def run_game() -> None:
    """Initialize the game and run the main loop."""
    pygame.init()
    pygame.mixer.init()

    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Alien Invasion")

    # Initialize statistics and Try Again button
    stats = GameStats(ai_settings)
    try_again_button = Button(screen, "Try Again")

    # Create player ship, bullets group, and alien fleet group
    ship = Ship(ai_settings, screen)
    bullets = Group()
    aliens = Group()

    # Build initial alien fleet
    gf.create_fleet(ai_settings, screen, ship, aliens)

    clock = pygame.time.Clock()

    # Main game loop
    while True:
        gf.check_events(
            ai_settings, screen, stats, try_again_button, ship, aliens, bullets
        )

        if stats.game_active:
            ship.update()
            gf.update_bullets(ai_settings, screen, stats, ship, aliens, bullets)
            gf.update_aliens(ai_settings, screen, stats, ship, aliens, bullets)

        gf.update_screen(
            ai_settings, screen, stats, ship, aliens, bullets, try_again_button
        )
        clock.tick(60)


if __name__ == "__main__":
    run_game()
