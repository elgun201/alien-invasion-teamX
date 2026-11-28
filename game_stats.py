"""Game statistics and state tracking for Alien Invasion."""


class GameStats:
    """Track statistics and active state for Alien Invasion."""

    def __init__(self, ai_settings) -> None:
        """Initialize statistics."""
        self.ai_settings = ai_settings
        self.ships_left = ai_settings.ship_limit
        self.game_active = True
        self.game_won = False
        self.score = 0

    def reset_stats(self) -> None:
        """Reset statistics for a new run or Try Again."""
        self.ships_left = self.ai_settings.ship_limit
        self.game_won = False
        self.score = 0
