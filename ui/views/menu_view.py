import pygame

from ui.theme import Theme
from ui.components.button import Button

from core.game_state import GameState


class MenuView:

    def __init__(self):

        self.title_font = pygame.font.SysFont(
            "malgungothic",
            56
        )

        self.button_font = pygame.font.SysFont(
            "malgungothic",
            17
        )

        self.tagline_font = pygame.font.SysFont(
            "malgungothic",
            24
        )

        self.start_button = Button(
            310,
            318,
            180,
            46,
            "START GAME"
        )

        self.settings_button = Button(
            310,
            382,
            180,
            46,
            "SETTINGS"
        )

        self.exit_button = Button(
            310,
            446,
            180,
            46,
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
            center=(400, 170)
        )

        screen.blit(
            title,
            title_rect
        )

        tagline = self.tagline_font.render(
            "Clean canvas. Crisp blocks.",
            True,
            Theme.TEXT
        )

        tagline_rect = tagline.get_rect(
            center=(400, 228)
        )

        screen.blit(
            tagline,
            tagline_rect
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
