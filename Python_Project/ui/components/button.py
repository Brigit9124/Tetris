import pygame

from ui.theme import Theme


class Button:

    def __init__(
        self,
        x,
        y,
        width,
        height,
        text
    ):

        self.rect = pygame.Rect(
            x,
            y,
            width,
            height
        )

        self.text = text

        self.hovered = False

    def update(self):

        mouse_pos = pygame.mouse.get_pos()

        self.hovered = self.rect.collidepoint(
            mouse_pos
        )

    def is_clicked(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                return self.hovered

        return False

    def draw(
        self,
        screen,
        font
    ):

        color = (
            Theme.ACCENT
            if self.hovered
            else Theme.PANEL
        )

        pygame.draw.rect(
            screen,
            color,
            self.rect,
            border_radius=12
        )

        pygame.draw.rect(
            screen,
            Theme.BORDER,
            self.rect,
            width=2,
            border_radius=12
        )

        text_surface = font.render(
            self.text,
            True,
            Theme.TEXT
        )

        text_rect = text_surface.get_rect(
            center=self.rect.center
        )

        screen.blit(
            text_surface,
            text_rect
        )