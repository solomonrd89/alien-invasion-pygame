"""
Game functions for Alien Invasion game.

This module contains all the game logic functions including event handling,
collision detection, fleet management, and game state management.
"""

import sys
import pygame as pg
from time import sleep
from bullet import Bullet
from alien import Alien


def check_events(ai_game):
    """Respond to keypresses and mouse events."""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            sys.exit()
        elif event.type == pg.KEYDOWN:
            check_keydown_events(event, ai_game)
        elif event.type == pg.KEYUP:
            check_keyup_events(event, ai_game)
        elif event.type == pg.MOUSEBUTTONDOWN:
            mouse_pos = pg.mouse.get_pos()
            check_play_button(ai_game, mouse_pos)


def check_keydown_events(event, ai_game):
    """Respond to keypresses."""
    if event.key == pg.K_RIGHT:
        ai_game.ship.moving_right = True
    elif event.key == pg.K_LEFT:
        ai_game.ship.moving_left = True
    elif event.key == pg.K_UP:
        ai_game.ship.moving_up = True
    elif event.key == pg.K_DOWN:
        ai_game.ship.moving_down = True
    elif event.key == pg.K_SPACE:
        fire_bullet(ai_game)
    elif event.key == pg.K_q:
        sys.exit()


def check_keyup_events(event, ai_game):
    """Respond to key releases."""
    if event.key == pg.K_RIGHT:
        ai_game.ship.moving_right = False
    elif event.key == pg.K_LEFT:
        ai_game.ship.moving_left = False
    elif event.key == pg.K_UP:
        ai_game.ship.moving_up = False
    elif event.key == pg.K_DOWN:
        ai_game.ship.moving_down = False


def fire_bullet(ai_game):
    """Create a new bullet and add it to the bullets group."""
    if len(ai_game.bullets) < ai_game.settings.bullets_allowed:
        new_bullet = Bullet(ai_game)
        ai_game.bullets.add(new_bullet)


def update_bullets(ai_game):
    """Update position of bullets and get rid of old bullets."""
    # Update bullet positions
    ai_game.bullets.update()

    # Get rid of bullets that have disappeared
    for bullet in ai_game.bullets.copy():
        if bullet.rect.bottom <= 0:
            ai_game.bullets.remove(bullet)

    check_bullet_alien_collisions(ai_game)


def check_bullet_alien_collisions(ai_game):
    """Respond to bullet-alien collisions."""
    # Remove any bullets and aliens that have collided
    collisions = pg.sprite.groupcollide(
        ai_game.bullets, ai_game.aliens, True, True)

    if collisions:
        for aliens in collisions.values():
            ai_game.stats.score += ai_game.settings.alien_points * len(aliens)
        ai_game.sb.prep_score()
        ai_game.sb.check_high_score()

    if not ai_game.aliens:
        # Destroy existing bullets and create new fleet
        ai_game.bullets.empty()
        create_fleet(ai_game)
        ai_game.settings.increase_speed()

        # Increase level
        ai_game.stats.level += 1
        ai_game.sb.prep_level()


def update_aliens(ai_game):
    """Check if the fleet is at an edge, then update positions."""
    check_fleet_edges(ai_game)
    ai_game.aliens.update()

    # Look for alien-ship collisions
    if pg.sprite.spritecollideany(ai_game.ship, ai_game.aliens):
        ship_hit(ai_game)

    # Look for aliens hitting the bottom of the screen
    check_aliens_bottom(ai_game)


def check_fleet_edges(ai_game):
    """Respond appropriately if any aliens have reached an edge."""
    for alien in ai_game.aliens.sprites():
        if alien.check_edges():
            change_fleet_direction(ai_game)
            break


def change_fleet_direction(ai_game):
    """Drop the entire fleet and change the fleet's direction."""
    for alien in ai_game.aliens.sprites():
        alien.rect.y += ai_game.settings.fleet_drop_speed
    ai_game.settings.fleet_direction *= -1


def ship_hit(ai_game):
    """Respond to the ship being hit by an alien."""
    if ai_game.stats.ships_left > 1:
        # Decrement ships_left, and update scoreboard
        ai_game.stats.ships_left -= 1
        ai_game.sb.prep_ships()

        # Get rid of any remaining aliens and bullets
        ai_game.aliens.empty()
        ai_game.bullets.empty()

        # Create a new fleet and center the ship
        create_fleet(ai_game)
        ai_game.ship.center_ship()

        # Pause
        sleep(0.5)
    else:
        ai_game.game_active = False
        pg.mouse.set_visible(True)


def check_aliens_bottom(ai_game):
    """Check if any aliens have reached the bottom of the screen."""
    screen_rect = ai_game.screen.get_rect()
    for alien in ai_game.aliens.sprites():
        if alien.rect.bottom >= screen_rect.bottom:
            # Treat this the same as if the ship got hit
            ship_hit(ai_game)
            break


def create_fleet(ai_game):
    """Create the fleet of aliens."""
    # Create an alien and find the number of aliens in a row
    # Spacing between each alien is equal to one alien width
    alien = Alien(ai_game)
    alien_width, alien_height = alien.rect.size
    available_space_x = ai_game.settings.screen_width - (2 * alien_width)
    number_aliens_x = available_space_x // (2 * alien_width)

    # Determine the number of rows of aliens that fit on the screen
    ship_height = ai_game.ship.rect.height
    available_space_y = (ai_game.settings.screen_height -
                        (3 * alien_height) - ship_height)
    number_rows = available_space_y // (2 * alien_height)

    # Create the full fleet of aliens
    for row_number in range(number_rows):
        for alien_number in range(number_aliens_x):
            create_alien(ai_game, alien_number, row_number)


def create_alien(ai_game, alien_number, row_number):
    """Create an alien and place it in the row."""
    alien = Alien(ai_game)
    alien_width, alien_height = alien.rect.size
    alien.x = alien_width + 2 * alien_width * alien_number
    alien.rect.x = alien.x
    alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
    ai_game.aliens.add(alien)


def check_play_button(ai_game, mouse_pos):
    """Start a new game when the player clicks Play."""
    button_clicked = ai_game.play_button.rect.collidepoint(mouse_pos)
    if button_clicked and not ai_game.game_active:
        # Reset the game settings
        ai_game.settings.initialize_dynamic_settings()

        # Reset the game statistics
        ai_game.stats.reset_stats()
        ai_game.game_active = True
        ai_game.sb.prep_score()
        ai_game.sb.prep_level()
        ai_game.sb.prep_ships()

        # Get rid of any remaining aliens and bullets
        ai_game.aliens.empty()
        ai_game.bullets.empty()

        # Create a new fleet and center the ship
        create_fleet(ai_game)
        ai_game.ship.center_ship()

        # Hide the mouse cursor
        pg.mouse.set_visible(False)
