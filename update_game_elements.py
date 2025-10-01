"""
Game element update functions for Alien Invasion.

This module contains functions to update bullets, aliens, and screen display.
It also handles game over and victory conditions.
"""

import pygame as pg
import pygame.font
import game_functions


def update_screen(ai_game):
    """Update images on the screen, and flip to the new screen."""
    ai_game.screen.fill(ai_game.settings.bg_color)

    # Draw all bullets
    for bullet in ai_game.bullets.sprites():
        bullet.draw_bullet()

    # Draw the ship and aliens
    ai_game.ship.blitme()
    ai_game.aliens.draw(ai_game.screen)

    # Draw the score information
    ai_game.sb.show_score()

    # Draw the play button if the game is inactive
    if not ai_game.game_active:
        ai_game.play_button.draw_button()

        # Show game over or victory message
        if ai_game.stats.ships_left == 0:
            show_game_over(ai_game)
        elif ai_game.stats.level >= ai_game.stats.max_level:
            show_victory(ai_game)

    # Make the most recently drawn screen visible
    pg.display.flip()


def show_game_over(ai_game):
    """Display game over message."""
    font = pygame.font.SysFont(None, 75)
    game_over_image = font.render("GAME OVER!", True, (255, 0, 0),
                                 ai_game.settings.bg_color)
    game_over_rect = game_over_image.get_rect()
    game_over_rect.center = ai_game.screen.get_rect().center
    game_over_rect.y -= 100  # Position above the play button
    ai_game.screen.blit(game_over_image, game_over_rect)


def show_victory(ai_game):
    """Display victory message."""
    font = pygame.font.SysFont(None, 75)
    victory_image = font.render("VICTORY!", True, (0, 255, 0),
                               ai_game.settings.bg_color)
    victory_rect = victory_image.get_rect()
    victory_rect.center = ai_game.screen.get_rect().center
    victory_rect.y -= 100  # Position above the play button
    ai_game.screen.blit(victory_image, victory_rect)

    # End the game
    ai_game.game_active = False
    pg.mouse.set_visible(True)
