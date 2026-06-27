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

        shadow_rect = self.rect.copy()
        shadow_rect.x += 4
        shadow_rect.y += 4

        pygame.draw.rect(
            screen,
            Theme.SHADOW,
            shadow_rect,
            border_radius=16
        )

        pygame.draw.rect(
            screen,
            Theme.PANEL,
            self.rect,
            border_radius=16
        )

        pygame.draw.rect(
            screen,
            Theme.BORDER,
            self.rect,
            width=2,
            border_radius=16
        )

        title_surface = title_font.render(
            self.title,
            True,
            Theme.TEXT_SECONDARY
        )

        screen.blit(
            title_surface,
            (
                self.rect.x + 15,
                self.rect.y + 12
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