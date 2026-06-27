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

        # 그림자
        shadow = self.rect.copy()

        shadow.x += 5
        shadow.y += 5

        pygame.draw.rect(
            screen,
            Theme.SHADOW,
            shadow,
            border_radius=18
        )

        # 패널 배경
        pygame.draw.rect(
            screen,
            Theme.PANEL,
            self.rect,
            border_radius=18
        )

        # 테두리
        pygame.draw.rect(
            screen,
            Theme.BORDER,
            self.rect,
            width=2,
            border_radius=18
        )

        # 제목
        if self.title:

            title_surface = font.render(
                self.title,
                True,
                Theme.TEXT
            )

            screen.blit(
                title_surface,
                (
                    self.rect.x + 15,
                    self.rect.y + 12
                )
            )

            # 제목 아래 구분선

            pygame.draw.line(
                screen,
                Theme.BORDER,
                (
                    self.rect.x + 10,
                    self.rect.y + 45
                ),
                (
                    self.rect.right - 10,
                    self.rect.y + 45
                ),
                2
            )