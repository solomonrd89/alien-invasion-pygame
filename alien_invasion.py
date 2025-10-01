"""
Alien Invasion Game

A complete space shooter game built with Pygame where the player controls
a ship to defend against waves of alien invaders.

Author: Solomon
Version: 2.0
"""

import pygame as pg
import game_functions
import update_game_elements
from settings import Settings
from ship import Ship
from game_stats import GameStatistics
from score_board import ScoreBoard
from button import Button


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pg.init()
        self.settings = Settings()
        self.clock = pg.time.Clock()

        # Set up the game window
        self.screen = pg.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pg.display.set_caption("Alien Invasion")

        # Create an instance to store game statistics and create a scoreboard
        self.stats = GameStatistics(self)
        self.sb = ScoreBoard(self)

        # Create game objects
        self.ship = Ship(self)
        self.bullets = pg.sprite.Group()
        self.aliens = pg.sprite.Group()

        # Create the fleet of aliens
        game_functions.create_fleet(self)

        # Make the Play button
        self.play_button = Button(self, "Play")

        # Start Alien Invasion in an inactive state
        self.game_active = False

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()

            if self.game_active:
                self._update_game()

            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        game_functions.check_events(self)

    def _update_game(self):
        """Update game objects."""
        # Update ship position
        self.ship.update_right_left()
        self.ship.update_up_down()

        # Update bullets and aliens
        game_functions.update_bullets(self)
        game_functions.update_aliens(self)

    def _update_screen(self):
        """Update images on the screen and flip to the new screen."""
        update_game_elements.update_screen(self)


if __name__ == "__main__":
    # Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()
