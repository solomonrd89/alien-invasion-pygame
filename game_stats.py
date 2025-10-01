"""
Game statistics for Alien Invasion game.

This module defines the GameStatistics class which tracks the current
game state including score, level, and ships remaining.
"""


class GameStatistics:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()

        # Start game in an inactive state  
        self.game_active = False

        # High score should never be reset
        self.high_score = 0
        self.max_level = 7

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
