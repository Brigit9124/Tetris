import pygame

from ui.components.button import Button
from ui.components.panel import Panel
from ui.components.card import Card

from ui.theme import Theme

from core.config import Config
from core.game_state import GameState


class GameView:

    def __init__(self):

        self.font = pygame.font.SysFont(
            "malgungothic",
            22
        )

        self.big_font = pygame.font.SysFont(
            "malgungothic",
            30
        )

        # 패널

        self.board_panel = Panel(
            190,
            10,
            350,
            660
        )

        self.hold_panel = Panel(
            20,
            20,
            150,
            180,
            "HOLD"
        )

        self.next_panel = Panel(
            560,
            20,
            220,
            420,
            "NEXT"
        )

        # 카드

        self.score_card = Card(
            20,
            240,
            150,
            90,
            "SCORE"
        )

        self.level_card = Card(
            20,
            350,
            150,
            90,
            "LEVEL"
        )

        self.lines_card = Card(
            20,
            460,
            150,
            90,
            "LINES"
        )

        self.pause_title_font = pygame.font.SysFont(
            "malgungothic",
            46
        )

        self.pause_button_font = pygame.font.SysFont(
            "malgungothic",
            24
        )

        self.resume_button = Button(
            275,
            285,
            250,
            60,
            "RESUME"
        )

        self.menu_button = Button(
            275,
            365,
            250,
            60,
            "MAIN MENU"
        )

    def handle_event(self, event, game):

        if self.resume_button.is_clicked(event):
            game.state = GameState.PLAYING

        elif self.menu_button.is_clicked(event):
            game.return_to_menu()

    def draw(self, screen, game):

        self.draw_background(screen)

        self.board_panel.draw(
            screen,
            self.font
        )

        self.hold_panel.draw(
            screen,
            self.font
        )

        self.next_panel.draw(
            screen,
            self.font
        )

        self.update_cards(game)

        self.score_card.draw(
            screen,
            self.font,
            self.big_font
        )

        self.level_card.draw(
            screen,
            self.font,
            self.big_font
        )

        self.lines_card.draw(
            screen,
            self.font,
            self.big_font
        )

        self.draw_board(screen, game)

        self.draw_hold(screen, game)

        self.draw_next(screen, game)

        if game.state == GameState.PAUSED:
            self.draw_pause_overlay(screen)

    def draw_background(self, screen):

        screen.fill(
            Theme.BACKGROUND
        )

    def update_cards(self, game):

        self.score_card.set_value(
            game.score_manager.score
        )

        self.level_card.set_value(
            game.score_manager.level
        )

        self.lines_card.set_value(
            game.score_manager.lines
        )

    def draw_board(self, screen, game):

        cell = Config.CELL_SIZE

        board_x = Config.BOARD_X
        board_y = Config.BOARD_Y

        # 격자

        for y in range(game.board.height):
            for x in range(game.board.width):

                rect = pygame.Rect(
                    board_x + x * cell,
                    board_y + y * cell,
                    cell,
                    cell
                )

                pygame.draw.rect(
                    screen,
                    Theme.BORDER,
                    rect,
                    1
                )

        # 고정 블록

        for x, y, color in (
            game.board.get_filled_cells()
        ):

            pygame.draw.rect(
                screen,
                color,
                (
                    board_x + x * cell,
                    board_y + y * cell,
                    cell,
                    cell
                )
            )

        # 현재 블록

        self.draw_ghost_piece(screen, game)

        for x, y in (
            game.current_piece.get_cells()
        ):

            pygame.draw.rect(
                screen,
                game.current_piece.color,
                (
                    board_x + x * cell,
                    board_y + y * cell,
                    cell,
                    cell
                )
            )

    def draw_ghost_piece(self, screen, game):

        ghost = game.get_ghost_piece()

        if ghost.y == game.current_piece.y:
            return

        cell = Config.CELL_SIZE

        for x, y in ghost.get_cells():

            rect = pygame.Rect(
                Config.BOARD_X + x * cell,
                Config.BOARD_Y + y * cell,
                cell,
                cell
            )

            pygame.draw.rect(
                screen,
                Theme.GHOST,
                rect,
                width=3
            )

    def draw_hold(self, screen, game):

        if game.hold_piece is None:
            return

        self.draw_mini_piece(
            screen,
            game.hold_piece,
            50,
            90
        )

    def draw_next(self, screen, game):

        start_y = 70

        for piece in game.next_queue:

            self.draw_mini_piece(
                screen,
                piece,
                610,
                start_y
            )

            start_y += 70

    def draw_mini_piece(
        self,
        screen,
        piece,
        x,
        y
    ):

        size = 18

        for row in range(len(piece.shape)):
            for col in range(
                len(piece.shape[row])
            ):

                if piece.shape[row][col]:

                    pygame.draw.rect(
                        screen,
                        piece.color,
                        (
                            x + col * size,
                            y + row * size,
                            size,
                            size
                        )
                    )

    def draw_pause_overlay(self, screen):

        overlay = pygame.Surface(
            (
                Config.WINDOW_WIDTH,
                Config.WINDOW_HEIGHT
            ),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 150))

        screen.blit(overlay, (0, 0))

        panel = pygame.Rect(220, 180, 360, 310)

        pygame.draw.rect(
            screen,
            Theme.PANEL,
            panel,
            border_radius=18
        )

        pygame.draw.rect(
            screen,
            Theme.BORDER,
            panel,
            width=2,
            border_radius=18
        )

        title = self.pause_title_font.render(
            "PAUSED",
            True,
            Theme.TEXT
        )

        title_rect = title.get_rect(
            center=(panel.centerx, 235)
        )

        screen.blit(title, title_rect)

        self.resume_button.update()
        self.menu_button.update()

        self.resume_button.draw(
            screen,
            self.pause_button_font
        )

        self.menu_button.draw(
            screen,
            self.pause_button_font
        )
