"""Game functions for events, fleet management, collisions, and rendering."""

import sys
import pygame

from alien import Alien
from bullet import Bullet


def check_keydown_events(event, ai_settings, screen, ship, bullets) -> None:
    """Respond to keypresses."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_SPACE:
        fire_bullet(ai_settings, screen, ship, bullets)
    elif event.key == pygame.K_q:
        pygame.quit()
        sys.exit()


def check_keyup_events(event, ship) -> None:
    """Respond to key releases."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = False
    elif event.key == pygame.K_LEFT:
        ship.moving_left = False


def check_events(
    ai_settings, screen, stats, try_again_button, ship, aliens, bullets
) -> None:
    """Respond to keypresses and mouse events."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            check_keydown_events(event, ai_settings, screen, ship, bullets)
        elif event.type == pygame.KEYUP:
            check_keyup_events(event, ship)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            check_try_again_button(
                ai_settings,
                screen,
                stats,
                try_again_button,
                ship,
                aliens,
                bullets,
                mouse_x,
                mouse_y,
            )


def check_try_again_button(
    ai_settings,
    screen,
    stats,
    try_again_button,
    ship,
    aliens,
    bullets,
    mouse_x: int,
    mouse_y: int,
) -> None:
    """Restart the game when Try Again is clicked while game is inactive."""
    if not stats.game_active and try_again_button.rect.collidepoint(mouse_x, mouse_y):
        ai_settings.fleet_direction = 1
        stats.reset_stats()
        stats.game_active = True

        aliens.empty()
        bullets.empty()

        create_fleet(ai_settings, screen, ship, aliens)
        ship.center_ship()


def fire_bullet(ai_settings, screen, ship, bullets) -> None:
    """Fire a bullet if the active bullet limit has not been reached."""
    if len(bullets) < ai_settings.bullets_allowed:
        new_bullet = Bullet(ai_settings, screen, ship)
        bullets.add(new_bullet)


def update_bullets(ai_settings, screen, stats, ship, aliens, bullets) -> None:
    """Update bullet positions, remove off-screen bullets, and handle hits."""
    bullets.update()

    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)

    pygame.sprite.groupcollide(bullets, aliens, True, True)

    # Trigger victory screen when all aliens are defeated
    if len(aliens) == 0:
        bullets.empty()
        stats.game_won = True
        stats.game_active = False


def get_number_aliens_x(ai_settings, alien_width: int) -> int:
    """Determine how many aliens fit in a single row."""
    available_space_x = ai_settings.screen_width - 2 * alien_width
    return max(1, int(available_space_x / (2 * alien_width)))


def get_number_rows(ai_settings, ship_height: int, alien_height: int) -> int:
    """Determine how many rows of aliens fit on the screen."""
    available_space_y = (
        ai_settings.screen_height - (3 * alien_height) - ship_height
    )
    return max(1, int(available_space_y / (2 * alien_height)))


def create_alien(
    ai_settings, screen, aliens, alien_number: int, row_number: int
) -> None:
    """Create an alien and place it in its grid row and column."""
    alien = Alien(ai_settings, screen)
    alien_width = alien.rect.width
    alien.x = alien_width + 2 * alien_width * alien_number
    alien.rect.x = int(alien.x)
    alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
    aliens.add(alien)


def create_fleet(ai_settings, screen, ship, aliens) -> None:
    """Create a full fleet of aliens."""
    alien = Alien(ai_settings, screen)
    number_aliens_x = get_number_aliens_x(ai_settings, alien.rect.width)
    number_rows = get_number_rows(
        ai_settings, ship.rect.height, alien.rect.height
    )

    for row_number in range(number_rows):
        for alien_number in range(number_aliens_x):
            create_alien(ai_settings, screen, aliens, alien_number, row_number)


def check_fleet_edges(ai_settings, aliens) -> None:
    """Drop and reverse fleet direction if any alien reaches a screen edge."""
    for alien in aliens.sprites():
        if alien.check_edges():
            change_fleet_direction(ai_settings, aliens)
            break


def change_fleet_direction(ai_settings, aliens) -> None:
    """Drop the entire fleet and flip horizontal direction."""
    for alien in aliens.sprites():
        alien.rect.y += ai_settings.fleet_drop_speed
    ai_settings.fleet_direction *= -1


def ship_hit(ai_settings, screen, stats, ship, aliens, bullets) -> None:
    """Respond to the ship being hit by an alien or aliens reaching bottom."""
    if stats.ships_left > 1:
        stats.ships_left -= 1

        aliens.empty()
        bullets.empty()

        ai_settings.fleet_direction = 1
        create_fleet(ai_settings, screen, ship, aliens)
        ship.center_ship()

        pygame.time.delay(500)
    else:
        stats.ships_left = 0
        stats.game_won = False
        stats.game_active = False


def check_aliens_bottom(ai_settings, screen, stats, ship, aliens, bullets) -> None:
    """Check if any aliens have reached the bottom of the screen."""
    screen_rect = screen.get_rect()
    for alien in aliens.sprites():
        if alien.rect.bottom >= screen_rect.bottom:
            ship_hit(ai_settings, screen, stats, ship, aliens, bullets)
            break


def update_aliens(ai_settings, screen, stats, ship, aliens, bullets) -> None:
    """Update fleet movement and check collisions with ship or bottom edge."""
    check_fleet_edges(ai_settings, aliens)
    aliens.update()

    if pygame.sprite.spritecollideany(ship, aliens):
        ship_hit(ai_settings, screen, stats, ship, aliens, bullets)

    check_aliens_bottom(ai_settings, screen, stats, ship, aliens, bullets)


def update_screen(
    ai_settings, screen, stats, ship, aliens, bullets, try_again_button
) -> None:
    """Update images on the screen and flip to the new screen."""
    screen.fill(ai_settings.bg_color)

    for bullet in bullets.sprites():
        bullet.draw_bullet()

    ship.blitme()
    aliens.draw(screen)

    # Draw Win / Game Over banner and Try Again button when inactive
    if not stats.game_active:
        title_font = pygame.font.SysFont(None, 72)
        if stats.game_won:
            banner_text = "YOU WON!"
            banner_color = (80, 235, 130)
        else:
            banner_text = "GAME OVER"
            banner_color = (255, 95, 95)

        banner_surf = title_font.render(banner_text, True, banner_color)
        banner_rect = banner_surf.get_rect()
        banner_rect.centerx = screen.get_rect().centerx
        banner_rect.centery = try_again_button.rect.top - 52
        screen.blit(banner_surf, banner_rect)

        try_again_button.draw_button()

    pygame.display.flip()
