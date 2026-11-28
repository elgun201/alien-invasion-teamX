"""UI button module for Alien Invasion."""

import pygame.font


class Button:
    """A simple clickable button rendered on the game screen."""

    def __init__(self, screen, msg: str = "Try Again") -> None:
        """Initialize button attributes."""
        self.screen = screen
        self.screen_rect = screen.get_rect()

        # Button dimensions and colors
        self.width = 220
        self.height = 56
        self.button_color = (45, 175, 105)
        self.hover_color = (60, 205, 125)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 42)

        # Center button on screen
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self._prep_msg(msg)

    def _prep_msg(self, msg: str) -> None:
        """Turn msg into a rendered image and center text on the button."""
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self) -> None:
        """Draw the button and its label to the screen."""
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.button_color
        pygame.draw.rect(self.screen, color, self.rect, border_radius=8)
        self.screen.blit(self.msg_image, self.msg_image_rect)
