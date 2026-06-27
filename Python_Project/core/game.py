import pygame

from core.board import Board
from core.bag import TetrominoBag
from core.score_manager import ScoreManager
from core.game_state import GameState
from core.config import Config

from ui.renderer import Renderer


class Game:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode(
            (
                Config.WINDOW_WIDTH,
                Config.WINDOW_HEIGHT
            )
        )

        pygame.display.set_caption(
            "Tetris"
        )

        pygame.key.set_repeat(150, 35)

        self.clock = pygame.time.Clock()

        self.renderer = Renderer()

        self.state = GameState.MENU

        self.board = Board()

        self.bag = TetrominoBag()

        self.score_manager = ScoreManager()

        self.current_piece = None

        self.hold_piece = None

        self.hold_used = False

        self.next_queue = []

        self.fall_timer = 0

        self.running = True

        self.initialize_game()

        self.lock_timer = 0

        self.lock_delay = 500


    def initialize_game(self):

        self.board.reset()
        self.bag = TetrominoBag()
        self.score_manager.reset()
        self.current_piece = None
        self.hold_piece = None
        self.hold_used = False
        self.fall_timer = 0

        self.next_queue = [
            self.bag.get_next()
            for _ in range(
                Config.NEXT_PIECE_COUNT
            )
        ]

        self.spawn_piece()

    def start_new_game(self):

        self.initialize_game()
        self.state = GameState.PLAYING

    def return_to_menu(self):

        self.initialize_game()
        self.state = GameState.MENU

    def spawn_piece(self):

        self.current_piece = (
            self.next_queue.pop(0)
        )

        self.next_queue.append(
            self.bag.get_next()
        )

        self.current_piece.set_position(
            3,
            0
        )

        self.hold_used = False

        if not self.board.valid_position(
            self.current_piece
        ):
            self.game_over()

    def game_over(self):

        self.state = GameState.GAME_OVER

    def move_piece(self, dx):

        self.current_piece.move(dx, 0)

        if not self.board.valid_position(
            self.current_piece
        ):
            self.current_piece.move(-dx, 0)

    def rotate_piece(self, clockwise=True):

        backup = (
            self.current_piece.copy()
        )

        if clockwise:
            self.current_piece.rotate_clockwise()
        else:
            self.current_piece.rotate_counter_clockwise()

        for dx in (0, -1, 1, -2, 2):

            self.current_piece.x = backup.x + dx

            if self.board.valid_position(
                self.current_piece
            ):
                return

        self.current_piece = backup

    def soft_drop(self):

        self.current_piece.move(0, 1)

        if not self.board.valid_position(
            self.current_piece
        ):

            self.current_piece.move(0, -1)

            self.lock_current_piece()

            return

        self.score_manager.add_soft_drop()

    def hard_drop(self):

        distance = 0

        while True:

            self.current_piece.move(0, 1)

            if not self.board.valid_position(
                self.current_piece
            ):
                self.current_piece.move(0, -1)
                break

            distance += 1

        self.score_manager.add_hard_drop(
            distance
        )

        self.lock_current_piece()

    def hold_current_piece(self):

        if self.hold_used:
            return

        self.hold_used = True

        if self.hold_piece is None:

            self.hold_piece = (
                self.current_piece
            )

            self.spawn_piece()

        else:

            self.current_piece, self.hold_piece = (
                self.hold_piece,
                self.current_piece
            )

            self.current_piece.set_position(
                3,
                0
            )

    def lock_current_piece(self):

        self.board.lock_piece(
            self.current_piece
        )

        cleared = (
            self.board.clear_lines()
        )

        self.score_manager.add_line_clear(
            cleared
        )

        self.spawn_piece()

    def update(self, dt):

        if self.state != GameState.PLAYING:
            return

        self.fall_timer += dt

        if (
            self.fall_timer >=
            self.score_manager.get_fall_delay()
        ):

            self.fall_timer = 0

            self.current_piece.move(0, 1)

            if not self.board.valid_position(
                self.current_piece
            ):

                self.current_piece.move(0, -1)

                self.lock_current_piece()

    def handle_event(self, event):

        if event.type == pygame.QUIT:
            self.running = False
            return

        if self.state == GameState.MENU:
            self.renderer.menu_view.handle_event(
                event,
                self
            )
            return

        if self.state == GameState.PAUSED:
            self.renderer.game_view.handle_event(
                event,
                self
            )

            if (
                event.type == pygame.KEYDOWN and
                event.key == pygame.K_ESCAPE
            ):
                self.state = GameState.PLAYING

            return

        if event.type != pygame.KEYDOWN:
            return

        if self.state == GameState.GAME_OVER:
            return

        match event.key:

            case pygame.K_LEFT | pygame.K_a:
                self.move_piece(-1)

            case pygame.K_RIGHT | pygame.K_d:
                self.move_piece(1)

            case pygame.K_DOWN | pygame.K_s:
                self.soft_drop()

            case pygame.K_UP | pygame.K_x:
                self.rotate_piece()

            case pygame.K_z:
                self.rotate_piece(False)

            case pygame.K_SPACE:
                self.hard_drop()

            case pygame.K_c:
                self.hold_current_piece()

            case pygame.K_ESCAPE:

                if self.state == GameState.PLAYING:
                    self.state = GameState.PAUSED

                elif self.state == GameState.PAUSED:
                    self.state = GameState.PLAYING

    def run(self):

        while self.running:

            dt = self.clock.tick(
                Config.FPS
            )

            for event in pygame.event.get():

                self.handle_event(
                    event
                )

            self.update(dt)

            self.renderer.draw(self.screen, self)
            pygame.display.flip()

        pygame.quit()
    
    def get_ghost_piece(self):

        ghost = self.current_piece.copy()

        while True:
            ghost.move(0,1)

            if not self.board.valid_position(ghost):
                ghost.move(0,-1)
                break
        return ghost
