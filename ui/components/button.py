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

        color = Theme.ACCENT_FOCUS if self.hovered else Theme.ACCENT

        pygame.draw.rect(
            screen,
            color,
            self.rect,
            border_radius=Theme.PILL_RADIUS
        )

        text_surface = font.render(
            self.text,
            True,
            Theme.TEXT_ON_DARK
        )

        text_rect = text_surface.get_rect(
            center=self.rect.center
        )

        screen.blit(
            text_surface,
            text_rect
        )
