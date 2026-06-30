import pygame

from ui.theme import Theme


class Panel:

    def __init__(
        self,
        x,
        y,
        width,
        height,
        title=""
    ):

        self.rect = pygame.Rect(
            x,
            y,
            width,
            height
        )

        self.title = title

    def draw(
        self,
        screen,
        font
    ):

        pygame.draw.rect(
            screen,
            Theme.PANEL,
            self.rect,
            border_radius=Theme.CARD_RADIUS
        )

        pygame.draw.rect(
            screen,
            Theme.BORDER,
            self.rect,
            width=1,
            border_radius=Theme.CARD_RADIUS
        )

        if self.title:

            title_surface = font.render(
                self.title,
                True,
                Theme.TEXT
            )

            screen.blit(
                title_surface,
                (
                    self.rect.x + 18,
                    self.rect.y + 15
                )
            )

            pygame.draw.line(
                screen,
                Theme.DIVIDER_SOFT,
                (
                    self.rect.x + 16,
                    self.rect.y + 50
                ),
                (
                    self.rect.right - 16,
                    self.rect.y + 50
                ),
                1
            )
