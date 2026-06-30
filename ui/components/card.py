import pygame

from ui.theme import Theme


class Card:

    def __init__(
        self,
        x,
        y,
        width,
        height,
        title,
        value=""
    ):

        self.rect = pygame.Rect(
            x,
            y,
            width,
            height
        )

        self.title = title
        self.value = value

    def set_value(self, value):

        self.value = str(value)

    def draw(
        self,
        screen,
        title_font,
        value_font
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

        title_surface = title_font.render(
            self.title,
            True,
            Theme.TEXT_SECONDARY
        )

        screen.blit(
            title_surface,
            (
                self.rect.x + 18,
                self.rect.y + 14
            )
        )

        value_surface = value_font.render(
            str(self.value),
            True,
            Theme.TEXT
        )

        value_rect = value_surface.get_rect(
            center=(
                self.rect.centerx,
                self.rect.centery + 12
            )
        )

        screen.blit(
            value_surface,
            value_rect
        )
