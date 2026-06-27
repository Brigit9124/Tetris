import pygame

from ui.theme import Theme
from ui.components.button import Button

from core.game_state import GameState


class MenuView:

    def __init__(self):

        self.title_font = pygame.font.SysFont(
            "malgungothic",
            64
        )

        self.button_font = pygame.font.SysFont(
            "malgungothic",
            28
        )

        self.start_button = Button(
            275,
            260,
            250,
            70,
            "START GAME"
        )

        self.settings_button = Button(
            275,
            360,
            250,
            70,
            "SETTINGS"
        )

        self.exit_button = Button(
            275,
            460,
            250,
            70,
            "EXIT"
        )

    def handle_event(
        self,
        event,
        game
    ):

        if self.start_button.is_clicked(event):

            game.start_new_game()

        elif self.settings_button.is_clicked(event):

            game.state = GameState.SETTINGS

        elif self.exit_button.is_clicked(event):

            game.running = False

    def draw(
        self,
        screen
    ):

        screen.fill(
            Theme.BACKGROUND
        )

        self.start_button.update()
        self.settings_button.update()
        self.exit_button.update()

        title = self.title_font.render(
            "TETRIS",
            True,
            Theme.TEXT
        )

        title_rect = title.get_rect(
            center=(400, 130)
        )

        screen.blit(
            title,
            title_rect
        )

        self.start_button.draw(
            screen,
            self.button_font
        )

        self.settings_button.draw(
            screen,
            self.button_font
        )

        self.exit_button.draw(
            screen,
            self.button_font
        )
