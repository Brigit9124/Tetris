from ui.views.game_view import GameView
from ui.views.menu_view import MenuView

from core.game_state import GameState


class Renderer:

    def __init__(self):

        self.game_view = GameView()
        self.menu_view = MenuView()

    def draw(self, screen, game):

        if game.state == GameState.MENU:

            self.menu_view.draw(screen)

        else:

            self.game_view.draw(
                screen,
                game
            )